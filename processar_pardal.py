#!/usr/bin/env python3
"""Gera e atualiza o radares.json (3 camadas) do Motocomputador v1.6.

Camadas:
  1. validados   -> base manual de Luis (coordenadas oficiais Google Earth /
                    comportamento / OSM). SEMPRE prevalece sobre base_aberta.
  2. vetados     -> blacklist persistente (ex.: JK km 41,3, JK 6585/7201).
                    Pontos externos proximos (<=100 m) sao ignorados.
  3. base_aberta -> Pardal MG (ODbL 1.0, © colaboradores do OpenStreetMap).
                    Coincidencias <=100 m com validados ou vetados sao
                    suprimidas sem alterar nem excluir nada da camada validados.

Uso:
  python3 processar_pardal.py radares-MG-2026-12-29.csv radares.json
  python3 processar_pardal.py radares-MG-2026-12-29.csv radares.json --apenas-ativos
"""
import csv
import json
import math
import sys
from datetime import datetime, timezone

RAIO_COINCIDENCIA_M = 100.0

def haversine_m(lat1, lon1, lat2, lon2):
    R = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * R * math.asin(math.sqrt(min(1.0, a)))

# Camada 1: 36 pontos ativos validados (v1.5 + remodelacoes/insercoes/correcoes de 30/12/2026)
VALIDADOS_BASE = [
    # Av. Amazonas (BH)
    {"id": "amazonas_3960", "nome": "Amazonas 3960", "lat": -19.93091, "lon": -43.97023,
     "limite_kmh": 60, "sentido": "Centro/Bairro", "rumo": 255, "tipo": "FIXED", "fonte": "OSM+manual"},
    {"id": "amazonas_contorno", "nome": "Amazonas x Contorno", "lat": -19.92946, "lon": -43.95730,
     "limite_kmh": 0, "sentido": "Centro/Bairro", "rumo": 255, "tipo": "RED_LIGHT", "fonte": "manual"},
    {"id": "amazonas_francisco_sa", "nome": "Amazonas x Francisco Sa", "lat": -19.93002, "lon": -43.95989,
     "limite_kmh": 0, "sentido": "Centro/Bairro", "rumo": 255, "tipo": "RED_LIGHT", "fonte": "manual"},

    # Av. Teresa Cristina (BH)
    {"id": "teresa_cristina_novo", "nome": "Teresa Cristina novo", "lat": -19.922752, "lon": -43.973954,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 256, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "teresa_cristina_888", "nome": "Teresa Cristina 888", "lat": -19.91722, "lon": -43.96528,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "teresa_cristina_manhumirim", "nome": "Teresa Cristina x Manhumirim", "lat": -19.92158, "lon": -43.97168,
     "limite_kmh": 0, "sentido": "Centro/Bairro", "rumo": 242, "tipo": "RED_LIGHT", "fonte": "manual"},

    # Av. Presidente Juscelino Kubitschek (BH/Contagem)
    {"id": "jk_4333", "nome": "JK 4333", "lat": -19.92399, "lon": -43.98251,
     "limite_kmh": 60, "sentido": "BH", "rumo": 88, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "jk_novo_1", "nome": "JK novo 1", "lat": -19.9317667, "lon": -43.9938444,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.9317,-43.9939"},
    {"id": "jk_novo_betim", "nome": "JK novo Betim", "lat": -19.9318528, "lon": -44.0138167,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 260, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Novo 30/12 (11h10); par deslocado do JK novo 2"},
    {"id": "jk_novo_2", "nome": "JK novo 2", "lat": -19.9328722, "lon": -44.0198083,
     "limite_kmh": 60, "sentido": "BH", "rumo": 75, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.9329,-44.0198; corrigido p/ so BH"},
    {"id": "jk_novo_3_bh", "nome": "JK novo 3 BH", "lat": -19.9369111, "lon": -44.0313361,
     "limite_kmh": 60, "sentido": "BH", "rumo": 70, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.936845,-44.031268; desmembrado p/ so BH"},
    {"id": "jk_novo_3_betim", "nome": "JK novo 3 Betim", "lat": -19.9368028, "lon": -44.0313333,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 250, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Novo 30/12 (11h12); par da pista contraria do JK novo 3 BH"},

    # Via Expressa (Contagem -> Betim)
    {"id": "ve_509_1095", "nome": "Via Expressa 509/1095", "lat": -19.9333639, "lon": -44.0355583,
     "limite_kmh": 60, "sentido": "BH", "rumo": 146, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.93351,-44.03537"},
    {"id": "ve_9100", "nome": "Via Expressa 9100", "lat": -19.92795, "lon": -44.04298,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "ve_novo_3550_9100_bh", "nome": "Via Expressa 3550-9100 BH", "lat": -19.9216306, "lon": -44.0495556,
     "limite_kmh": 60, "sentido": "BH", "rumo": 143, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Novo 30/12 (#10 da sequencia BH)"},
    {"id": "ve_3550", "nome": "Via Expressa 3550", "lat": -19.91886, "lon": -44.05180,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "ve_4435", "nome": "Via Expressa 4435", "lat": -19.91949, "lon": -44.05751,
     "limite_kmh": 60, "sentido": "BH", "rumo": 51, "tipo": "FIXED", "fonte": "manual+comportamento",
     "suprimir_se_recente": "ve_12311", "janela_supressao_s": 30,
     "obs": "Suprime bip duplicado logo apos VE 12311 (~286 m)"},
    {"id": "ve_12311", "nome": "Via Expressa 12311", "lat": -19.9214583, "lon": -44.0592750,
     "limite_kmh": 60, "sentido": "BH", "rumo": 18, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.92144,-44.05933"},
    {"id": "ve_5480_5500", "nome": "Via Expressa 5480/5500", "lat": -19.9267000, "lon": -44.0671583,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.92661,-44.06710 (Viaduto Beatriz)"},
    {"id": "ve_3050_7000", "nome": "Via Expressa 3050/7000", "lat": -19.93044, "lon": -44.07884,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 220, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "ve_7401_11180", "nome": "Via Expressa 7401/11180", "lat": -19.9332778, "lon": -44.0807111,
     "limite_kmh": 60, "sentido": "BH", "rumo": 25, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.93334,-44.08077"},
    {"id": "ve_tropical", "nome": "Via Expressa Tropical", "lat": -19.931759, "lon": -44.095328,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 306, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "ve_km22", "nome": "Via Expressa novo km22", "lat": -19.926902, "lon": -44.105868,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 270, "tipo": "FIXED", "fonte": "OSM+comportamento",
     "obs": "Corrigido de ambos p/ so Betim (falso na ida 30/12)"},
    {"id": "ve_2190", "nome": "Via Expressa 2190", "lat": -19.9267778, "lon": -44.1101472,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.92667,-44.11010"},
    {"id": "ve_11365", "nome": "Via Expressa 11365", "lat": -19.9269139, "lon": -44.1156278,
     "limite_kmh": 60, "sentido": "BH", "rumo": 89, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.92687,-44.11561"},
    {"id": "ve_12122", "nome": "Via Expressa 12122", "lat": -19.92657, "lon": -44.12344,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "ve_novo_12122_bh", "nome": "Via Expressa 12122 BH", "lat": -19.9268194, "lon": -44.1252861,
     "limite_kmh": 60, "sentido": "BH", "rumo": 90, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Novo 30/12 (#4 da sequencia BH); par deslocado do 12122"},
    {"id": "ve_1235_ipiranga", "nome": "Via Expressa 1235 Ipiranga", "lat": -19.9298111, "lon": -44.1375278,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.929639,-44.137674; corrigido de Betim p/ ambos"},
    {"id": "ve_futuro_terminal", "nome": "Via Expressa futuro terminal", "lat": -19.934757, "lon": -44.143237,
     "limite_kmh": 60, "sentido": "Betim", "rumo": 257, "tipo": "FIXED", "fonte": "relato_Luis"},
    {"id": "mater_dei", "nome": "Mater Dei", "lat": -19.9414083, "lon": -44.1469917,
     "limite_kmh": 60, "sentido": "ambos", "rumo": -1, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Remodelado de -19.9414,-44.1471"},
    {"id": "alterosa_casa", "nome": "Alterosa", "lat": -19.9508, "lon": -44.1522,
     "limite_kmh": 60, "sentido": "casa", "rumo": 207, "tipo": "FIXED", "fonte": "OSM+comportamento"},
    {"id": "alterosa_ida_bh", "nome": "Alterosa ida BH", "lat": -19.9538417, "lon": -44.1509028,
     "limite_kmh": 60, "sentido": "BH", "rumo": 27, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Novo 30/12 (#1 da sequencia BH); limite 60 declarado"},

    # BR-381 / Fernao Dias (Betim -> Sao Joaquim de Bicas)
    {"id": "br381_contorno_betim", "nome": "BR-381 Contorno Betim", "lat": -19.957736, "lon": -44.152079,
     "limite_kmh": 80, "sentido": "casa", "rumo": 226, "tipo": "FIXED", "fonte": "relato_Luis"},
    {"id": "br381_bandeirantes", "nome": "BR-381 Bandeirantes", "lat": -19.9666, "lon": -44.1789,
     "limite_kmh": 80, "sentido": "casa", "rumo": 220, "tipo": "FIXED", "fonte": "relato+comportamento"},
    {"id": "br381_km493_3", "nome": "BR-381 km 493,3", "lat": -20.03263, "lon": -44.23952,
     "limite_kmh": 80, "sentido": "Sul/crescente", "rumo": 238, "tipo": "FIXED", "fonte": "multa+GPS"},
    {"id": "br381_km494_9_bh", "nome": "BR-381 km 494,9 BH", "lat": -20.0384444, "lon": -44.2532222,
     "limite_kmh": 110, "sentido": "BH", "rumo": 84, "tipo": "FIXED", "fonte": "Luis_Earth_2026-12-30",
     "obs": "Inserido 30/12; limite 110 declarado; rumo GPS ida ~84 graus"},
]

# Camada 2: vetados / desativados (nao reativar por base externa)
VETADOS_BASE = [
    {"id": "jk_km41_3_vetado", "nome": "JK candidato km 41,3", "lat": -19.926888, "lon": -43.987858,
     "raio_m": 100, "motivo": "Vetado por Luis em 2026-12-30 (Google Earth)"},
    {"id": "jk_6585_desativado", "nome": "JK 6585 pista lateral", "lat": -19.93589, "lon": -44.02637,
     "raio_m": 100, "motivo": "Pista lateral sem reducao (v1.5)"},
    {"id": "jk_7201_desativado", "nome": "JK 7201 pista lateral", "lat": -19.93577, "lon": -44.02612,
     "raio_m": 100, "motivo": "Pista lateral sem reducao (v1.5)"},
    {"id": "jk_80_refutado_a", "nome": "OSM 80 JK -19.9328,-44.0085", "lat": -19.932838, "lon": -44.008509,
     "raio_m": 60, "motivo": "Refutado pelo comportamento (passagem 84-113 km/h)"},
    {"id": "jk_80_refutado_b", "nome": "OSM 80 JK -19.9348,-44.0044", "lat": -19.934788, "lon": -44.004416,
     "raio_m": 60, "motivo": "Refutado pelo comportamento (passagem 84-114 km/h)"},
]

def processar(csv_path, json_out, apenas_ativos=True):
    base_aberta = []
    ign_inativos = 0
    ign_validados = 0
    ign_vetados = 0
    total_csv = 0

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            total_csv += 1
            active = int(float(row["active"])) if row.get("active") else 1
            if apenas_ativos and active == 0:
                ign_inativos += 1
                continue
            lat = float(row["lat"])
            lon = float(row["lng"])
            kind = (row.get("kind") or "FIXED").strip().upper()
            lim_raw = (row.get("limit_kmh") or "").strip()
            lim = int(round(float(lim_raw))) if lim_raw else (0 if kind == "RED_LIGHT" else 60)
            lim_conhecido = bool(lim_raw)
            src = (row.get("source") or "PARDAL").strip()
            dir_raw = (row.get("direction_deg") or "").strip()
            rumo = round(float(dir_raw), 1) if dir_raw else -1

            if any(haversine_m(lat, lon, v["lat"], v["lon"]) <= RAIO_COINCIDENCIA_M for v in VALIDADOS_BASE):
                ign_validados += 1
                continue
            if any(haversine_m(lat, lon, v["lat"], v["lon"]) <= v.get("raio_m", RAIO_COINCIDENCIA_M) for v in VETADOS_BASE):
                ign_vetados += 1
                continue

            base_aberta.append({
                "id": f"pardal_{i+1}",
                "nome": f"Pardal {src} {lim}km/h" if kind == "FIXED" and lim > 0 else f"Pardal Sinal {src}",
                "lat": round(lat, 6),
                "lon": round(lon, 6),
                "limite_kmh": 0 if kind == "RED_LIGHT" else lim,
                "limite_estimado": (kind == "FIXED" and not lim_conhecido),
                "sentido": "desconhecido" if rumo < 0 else f"{int(round(rumo))}°",
                "rumo": rumo,
                "tipo": kind,
                "fonte": src,
                "ativo": active == 1,
            })

    saida = {
        "versao_schema": 1,
        "versao_base": "1.6",
        "gerado_em": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "atribuicao": "Camada base_aberta: Pardal MG (dados-2026-12-29), licenca ODbL 1.0, © colaboradores do OpenStreetMap. Fontes: ANTT, BHTRANS, DER-MG, DNIT, INMETRO, JUIZ-DE-FORA, OSM, PRF. A sinalizacao da via sempre prevalece.",
        "estatisticas": {
            "validados": len(VALIDADOS_BASE),
            "vetados": len(VETADOS_BASE),
            "base_aberta": len(base_aberta),
            "csv_total": total_csv,
            "suprimidos_por_validados": ign_validados,
            "suprimidos_por_vetados": ign_vetados,
            "inativos_filtrados": ign_inativos,
        },
        "validados": VALIDADOS_BASE,
        "vetados": VETADOS_BASE,
        "base_aberta": base_aberta,
    }

    with open(json_out, "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, separators=(",", ":"))
    return saida

if __name__ == "__main__":
    csv_in = sys.argv[1] if len(sys.argv) > 1 else "radares-MG-2026-12-29.csv"
    out = sys.argv[2] if len(sys.argv) > 2 else "radares.json"
    so_ativos = "--incluir-inativos" not in sys.argv
    res = processar(csv_in, out, apenas_ativos=so_ativos)
    print(json.dumps(res["estatisticas"], indent=2, ensure_ascii=False))
