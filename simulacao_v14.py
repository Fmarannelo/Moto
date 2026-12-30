#!/usr/bin/env python3
"""Simulacao offline v1.3 vs v1.4 (filtro lateral + rumos corrigidos).

Replica a logica de alerta do MainActivity: radar de velocidade mais
proximo no sentido ok; bip ao cruzar 300 m, uma vez por passagem
(aglomerado <=200 m marcado junto, rearmamento ao afastar >550 m,
minimo 15 s entre bips). Sirene armada para o mesmo ponto.

v1.4: rumos VE 9100/3550/12122/2190 -> ambos (-1); VE 12311 -> 18;
filtro lateral: so alerta se distancia lateral estimada
d*|sin(rumoGPS - rumoAtePonto)| <= 45 m (sem rumo/velocidade baixa,
nao bloqueia: nao da para estimar).
"""
import csv, math, sys
from datetime import datetime, timezone, timedelta

TZ = timezone(timedelta(hours=-3))

# nome, lat, lon, limite, rumo v1.3, rumo v1.4
RADARES = [
    ("Amazonas 3960", -19.93091, -43.97023, 60, 255, 255),
    ("JK 4333", -19.92399, -43.98251, 60, -1, -1),
    ("JK 6585", -19.93589, -44.02637, 60, 57, 57),
    ("JK 7201", -19.93577, -44.02612, 60, 57, 57),
    ("Via Expressa 509/1095", -19.93351, -44.03537, 60, -1, -1),
    ("Via Expressa 2190", -19.92667, -44.11010, 60, 281, -1),
    ("Via Expressa 3050/7000", -19.93044, -44.07884, 60, -1, -1),
    ("Via Expressa 3550", -19.91886, -44.05180, 60, 327, -1),
    ("Via Expressa 4435", -19.91949, -44.05751, 60, 51, 51),
    ("Via Expressa 5480/5500", -19.92661, -44.06710, 60, -1, -1),
    ("Via Expressa 7401/11180", -19.93334, -44.08077, 60, -1, -1),
    ("Via Expressa 9100", -19.92795, -44.04298, 60, 331, -1),
    ("Via Expressa 11365", -19.92687, -44.11561, 60, 89, 89),
    ("Via Expressa 12122", -19.92657, -44.12344, 60, 271, -1),
    ("Via Expressa 12311", -19.92144, -44.05933, 60, 199, 18),
    ("Teresa Cristina 888", -19.91722, -43.96528, 60, -1, -1),
    ("BR-381 km 493,3", -20.03263, -44.23952, 80, 238, 238),
]

def dist_m(lat1, lon1, lat2, lon2):
    R = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2 * R * math.asin(math.sqrt(a))

def rumo_ate(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1)*math.sin(p2) - math.sin(p1)*math.cos(p2)*math.cos(dl)
    return (math.degrees(math.atan2(y, x)) + 360) % 360

def dif_ang(a, b):
    d = abs(a - b) % 360
    return 360 - d if d > 180 else d

def simular(path, versao):
    """versao: 13 ou 14. Retorna lista de bips (hora, nome, dist, vel, lateral)."""
    rows = list(csv.DictReader(open(path)))
    # CSVs antigos sem rumo_graus: deriva o rumo das posicoes GPS
    # (janela de ~30 m de deslocamento).
    pos = []
    for n_linha, r in enumerate(rows):
        try: pos.append((float(r['lat']), float(r['lon'])))
        except (ValueError, KeyError): pos.append((0, 0))
    rumos_derivados = []
    for i, (la, lo) in enumerate(pos):
        rumo_d = -1
        for j in range(i + 1, min(i + 200, len(pos))):
            if pos[j][0] and dist_m(la, lo, pos[j][0], pos[j][1]) >= 30:
                rumo_d = rumo_ate(la, lo, pos[j][0], pos[j][1]); break
        rumos_derivados.append(rumo_d)
    bip_feito = [False] * len(RADARES)
    ultimo_bip_ms = -10**18
    bips = []
    for n_linha, r in enumerate(rows):
        try:
            lat, lon = float(r['lat']), float(r['lon'])
            vel = float(r['velocidade_gps_ms']) * 3.6
            rumo = float(r.get('rumo_graus') or -1)
            if rumo < 0: rumo = rumos_derivados[n_linha]
            ts = int(r['timestamp_ms'])
        except (ValueError, KeyError):
            continue
        if lat == 0 and lon == 0:
            continue
        dists = [dist_m(lat, lon, rd[1], rd[2]) for rd in RADARES]
        for i, d in enumerate(dists):
            if d > 550:
                bip_feito[i] = False
        # mais proximo elegivel a alertar
        idx_ok, menor_ok, lat_ok = -1, float('inf'), -1
        for i, rd in enumerate(RADARES):
            rumo_fisc = rd[4] if versao == 13 else rd[5]
            if rumo_fisc >= 0:
                if vel <= 10 or rumo < 0 or dif_ang(rumo, rumo_fisc) > 60:
                    continue
            lateral = -1
            if versao == 14 and vel > 10 and rumo >= 0:
                lateral = dists[i] * abs(math.sin(math.radians(
                    dif_ang(rumo, rumo_ate(lat, lon, rd[1], rd[2])))))
                if lateral > 45:
                    continue
            if dists[i] < menor_ok:
                menor_ok, idx_ok, lat_ok = dists[i], i, lateral
        if menor_ok <= 300 and idx_ok >= 0 and not bip_feito[idx_ok]:
            for i, rd in enumerate(RADARES):
                if dist_m(RADARES[idx_ok][1], RADARES[idx_ok][2],
                          rd[1], rd[2]) <= 200:
                    bip_feito[i] = True
            if ts - ultimo_bip_ms >= 15000:
                ultimo_bip_ms = ts
                hora = datetime.fromtimestamp(ts/1000, TZ).strftime('%H:%M:%S')
                bips.append((hora, RADARES[idx_ok][0], menor_ok,
                             float(r['velocidade_suavizada_kmh']), lat_ok))
    return bips

if __name__ == '__main__':
    for path in sys.argv[1:]:
        print(f"\n== {path.split('/')[-1]} ==")
        for v in (13, 14):
            bips = simular(path, v)
            print(f"v1.{v-10}: {len(bips)} bips")
            for hora, nome, d, vel, lateral in bips:
                lat_txt = f" lateral {lateral:.0f} m" if lateral >= 0 else ""
                print(f"  {hora} {nome} a {d:.0f} m, {vel:.0f} km/h{lat_txt}")
