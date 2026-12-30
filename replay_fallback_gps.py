#!/usr/bin/env python3
"""Replay offline do fallback de potencia da v0.10 sobre o CSV do
primeiro pedal real (21/12/2026), simulando SEM calibracao: a grade
da potencia vem so da altitude do GPS em janela de 40 m, como no app
(altitude EMA 0,2/fix em movimento, grade EMA 0,3, clamp +-15%,
aceleracao GPS suavizada e limitada a +-1,5 m/s2, potencia limitada
a 0-600 W e suavizada com tau 2,5 s).

Uso: python3 replay_fallback_gps.py [caminho_do_csv]
Referencias da analise (recalc. energetico): subida curta ~208 W,
estendida ~156 W, miolo da curta ~199 W com grade real 6,4-7,6%.
Limitacao: o CSV grava a 10 Hz com posicoes repetidas entre fixes;
o replay usa os fixes unicos (~0,85 Hz), aproximacao fiel o bastante
do onLocationChanged, mas nao identica amostra a amostra.
"""
import csv
import math
import sys

CSV = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/hatch/workspace/user/files/pedal_20261221_194613.csv"

SEGMENTOS = {
    "subida curta": ((-20.025990, -44.271167),
                     (-20.02018216591401, -44.2697876095304), 208),
    "subida estendida": ((-20.03174724870955, -44.26710873240197),
                         (-20.02018216591401, -44.2697876095304), 156),
}


def haversine_m(lat1, lon1, lat2, lon2):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


rows = []
with open(CSV) as f:
    for r in csv.DictReader(f):
        rows.append({k: float(v) for k, v in r.items()})

# janelas dos segmentos (raio 10 m, inicio -> fim), como no app
janelas = {}
for nome, (ini, fim, _ref) in SEGMENTOS.items():
    t0 = None
    for r in rows:
        if t0 is None and haversine_m(r["lat"], r["lon"], *ini) <= 10:
            t0 = r["timestamp_ms"]
        elif t0 is not None and haversine_m(r["lat"], r["lon"], *fim) <= 10:
            janelas[nome] = (t0, r["timestamp_ms"])
            break

# fixes unicos de GPS
fixes, ultimo = [], None
for r in rows:
    chave = (r["lat"], r["lon"], r["altitude_m"])
    if chave != ultimo:
        fixes.append(r)
        ultimo = chave

dist = 0.0
prev = None
alt_suav = None
historico = []          # (distancia_m, altitude_suavizada)
grade_suav = 0.0
grade_disponivel = False
acel = 0.0
v_prev = t_prev = None
pot_suav = 0.0
saida = []              # (t, v, grade_pct, potencia_exibida, distancia)

for r in fixes:
    v, t = r["velocidade_gps_ms"], r["timestamp_ms"]
    if prev is not None:
        d = haversine_m(prev["lat"], prev["lon"], r["lat"], r["lon"])
        if d < 100 and v > 0.833:
            dist += d
    prev = r
    if t_prev is not None and t > t_prev:
        dt = (t - t_prev) / 1000.0
        if dt > 0.2:
            acel = 0.7 * acel + 0.3 * ((v - v_prev) / dt)
    dt_fix = (t - t_prev) / 1000.0 if t_prev is not None else 1.0
    v_prev, t_prev = v, t

    if alt_suav is None:
        alt_suav = r["altitude_m"]
    elif v > 0.833:
        alt_suav = 0.8 * alt_suav + 0.2 * r["altitude_m"]
    if not historico or dist - historico[-1][0] >= 2:
        historico.append((dist, alt_suav))
    while len(historico) > 1 and historico[0][0] < dist - 90:
        historico.pop(0)
    candidato = None
    for amostra in historico:
        if amostra[0] <= dist - 40:
            candidato = amostra
        else:
            break
    if candidato is not None and dist - candidato[0] >= 25:
        grade = (alt_suav - candidato[1]) / (dist - candidato[0]) * 100.0
        grade = max(-15.0, min(15.0, grade))
        grade_suav = 0.7 * grade_suav + 0.3 * grade if grade_disponivel else grade
        grade_disponivel = True

    g = (grade_suav if grade_disponivel else 0.0) / 100.0
    a = max(-1.5, min(1.5, acel))
    p = (100 * 9.81 * g * v + 0.008 * 100 * 9.81 * v
         + 0.5 * 1.05 * 0.40 * v ** 3 + 100 * a * v) / 0.97
    alvo = max(0.0, min(600.0, p))
    if v < 0.3:
        pot_suav = 0.0
    elif 0 < dt_fix < 2:
        pot_suav += (alvo - pot_suav) * (dt_fix / (2.5 + dt_fix))
    else:
        pot_suav = alvo
    saida.append((t, v, grade_suav if grade_disponivel else None, pot_suav, dist))


def mediana(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2]


print(f"CSV: {len(rows)} amostras, {len(fixes)} fixes unicos de GPS")
velhas = [r["potencia_w"] for r in rows if r["velocidade_gps_ms"] > 0.833]
print(f"v0.9 (tela): potencia zerada em "
      f"{100 * sum(1 for p in velhas if p == 0) / len(velhas):.1f}% das "
      f"amostras em movimento")
for nome, (_ini, _fim, ref) in SEGMENTOS.items():
    t0, t1 = janelas[nome]
    s = [o for o in saida if t0 <= o[0] <= t1]
    ps = [o[3] for o in s]
    gs = [o[2] for o in s if o[2] is not None]
    print(f"{nome}: {(t1 - t0) / 1000:.0f} s, grade GPS media "
          f"{sum(gs) / len(gs):.2f}%, potencia fallback media "
          f"{sum(ps) / len(ps):.0f} W, mediana {mediana(ps):.0f} W "
          f"(referencia energetica ~{ref} W)")
t0, t1 = janelas["subida curta"]
d0 = next(o[4] for o in saida if o[0] >= t0)
miolo = [o for o in saida if t0 <= o[0] <= t1 and 300 <= o[4] - d0 <= 560]
print(f"miolo da curta (300-560 m): grade GPS media "
      f"{sum(o[2] for o in miolo) / len(miolo):.2f}%, mediana "
      f"{mediana([o[2] for o in miolo]):.2f}% (real 6,4-7,6%), potencia "
      f"media {sum(o[3] for o in miolo) / len(miolo):.0f} W (ref. ~199 W)")
mov = [o for o in saida if o[1] > 0.833]
ps = [o[3] for o in mov]
print(f"pedal em movimento: potencia fallback media {sum(ps) / len(ps):.0f} W, "
      f"mediana {mediana(ps):.0f} W, p95 {sorted(ps)[int(0.95 * len(ps))]:.0f} W, "
      f"max {max(ps):.0f} W, >1 W em "
      f"{100 * sum(1 for p in ps if p > 1) / len(ps):.1f}% das amostras")
