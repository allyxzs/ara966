"""Núcleo do ARA 966 — Bioacústica.

Paisagem sonora PROCEDURAL e SIMULADA (rotulada): nenhum áudio real é
gravado ou analisado. Geramos, com seed fixa, uma grade tempo×frequência
de "energia" por banda, plantamos eventos fictícios de espécies
inventadas, e rodamos um detector de brinquedo (limiar por banda) para
medir acertos, falsos alarmes e perdas. Índices acústicos (ACI/ADI/BI)
são versões simplificadas de brinquedo, só para intuição.
"""
from __future__ import annotations

import math

AVISO = ("SIMULAÇÃO ROTULADA: paisagem sonora procedural com espécies "
         "fictícias. Não grava nem identifica sons reais; índices são "
         "de brinquedo, para aprender o método.")

# Espécies fictícias: nome, banda central (Hz), largura (Hz), sílabas/min típicas
ESPECIES = [
    {"nome": "sabiá-de-vidro (fictício)", "hz": 3200, "largura": 500, "taxa": 9},
    {"nome": "perereca-lanterna (fictícia)", "hz": 1800, "largura": 300, "taxa": 14},
    {"nome": "grilo-serra (fictício)", "hz": 5200, "largura": 700, "taxa": 22},
    {"nome": "coruja-de-papel (fictícia)", "hz": 700, "largura": 200, "taxa": 4},
    {"nome": "cigarra-relógio (fictícia)", "hz": 6800, "largura": 900, "taxa": 16},
]
BANDAS_HZ = [500, 1000, 1800, 3200, 5200, 6800, 9000]
PARAMS_DEMO = {"seed": 966, "duracao_s": 60, "limiar": 0.62, "chuva": 0.25,
               "vento": 0.15, "data_referencia": "2026-12-16"}


class LCG:
    """Gerador determinístico simples (mesma seed, mesma mata)."""

    def __init__(self, seed: int):
        self.estado = (seed * 2654435761) % (2 ** 32) or 1

    def proximo(self) -> float:
        self.estado = (1664525 * self.estado + 1013904223) % (2 ** 32)
        return self.estado / 2 ** 32


def _validar(p: dict) -> dict:
    q = dict(PARAMS_DEMO)
    q.update({k: v for k, v in (p or {}).items() if k in PARAMS_DEMO})
    q["seed"] = int(q["seed"]); q["duracao_s"] = int(q["duracao_s"])
    for k in ("limiar", "chuva", "vento"):
        q[k] = float(q[k])
    if not 10 <= q["duracao_s"] <= 300:
        raise ValueError("duracao_s precisa estar entre 10 e 300")
    if not 0.1 <= q["limiar"] <= 0.99:
        raise ValueError("limiar precisa estar entre 0.1 e 0.99")
    for k in ("chuva", "vento"):
        if not 0.0 <= q[k] <= 1.0:
            raise ValueError(f"{k} precisa estar entre 0 e 1")
    return q


def analisar(params: dict | None = None) -> dict:
    """Gera a paisagem, planta eventos e roda o detector de limiar."""
    p = _validar(params or {})
    rng = LCG(p["seed"])
    dur = p["duracao_s"]
    # grade[t][banda] = energia 0..1 (fundo: chuva nas bandas altas,
    # vento nas baixas, ruído de fundo em todas)
    grade = []
    for _t in range(dur):
        linha = []
        for hz in BANDAS_HZ:
            fundo = 0.12 + 0.14 * rng.proximo()
            fundo += p["chuva"] * 0.55 * (hz / 9000.0)          # chuva: chiado agudo
            fundo += p["vento"] * 0.48 * (1.0 - hz / 9000.0)    # vento: ronco grave
            linha.append(min(0.95, fundo))
        grade.append(linha)

    # planta eventos fictícios (a "verdade" da simulação)
    eventos = []
    for esp in ESPECIES:
        banda = min(range(len(BANDAS_HZ)),
                    key=lambda i: abs(BANDAS_HZ[i] - esp["hz"]))
        esperado = esp["taxa"] * dur / 60.0
        n = max(1, round(esperado * (0.7 + 0.6 * rng.proximo())))
        for _ in range(n):
            t = int(rng.proximo() * (dur - 2))
            intensidade = 0.55 + 0.45 * rng.proximo()
            eventos.append({"especie": esp["nome"], "t_s": t, "hz": esp["hz"],
                            "banda": banda, "intensidade": round(intensidade, 3)})
            grade[t][banda] = min(1.0, grade[t][banda] + intensidade * 0.75)
            if t + 1 < dur:  # eco/sílaba seguinte, mais fraca
                grade[t + 1][banda] = min(1.0, grade[t + 1][banda] + intensidade * 0.3)
    eventos.sort(key=lambda e: (e["t_s"], e["hz"]))

    # detector de brinquedo: célula acima do limiar vira detecção
    deteccoes = []
    for t in range(dur):
        for b, hz in enumerate(BANDAS_HZ):
            if grade[t][b] >= p["limiar"]:
                deteccoes.append({"t_s": t, "hz": hz, "banda": b,
                                  "energia": round(grade[t][b], 3)})
    # casa detecção com evento plantado (±1 s, mesma banda)
    usados, acertos = set(), 0
    for d in deteccoes:
        for i, e in enumerate(eventos):
            if i not in usados and e["banda"] == d["banda"] and abs(e["t_s"] - d["t_s"]) <= 1:
                usados.add(i); acertos += 1; break
    falsos = len(deteccoes) - acertos
    perdidos = len(eventos) - len(usados)
    precisao = acertos / len(deteccoes) if deteccoes else 0.0
    revocacao = len(usados) / len(eventos) if eventos else 0.0

    # índices acústicos de brinquedo (simplificações rotuladas)
    aci = sum(abs(grade[t][b] - grade[t - 1][b])
              for t in range(1, dur) for b in range(len(BANDAS_HZ))) / dur
    medias = [sum(grade[t][b] for t in range(dur)) / dur for b in range(len(BANDAS_HZ))]
    total = sum(medias) or 1.0
    adi = -sum((m / total) * math.log(m / total) for m in medias if m > 0)  # Shannon
    bi = sum(max(0.0, m - min(medias)) for m in medias[2:6])  # "biofonia" 1,8–6,8 kHz

    por_especie = []
    for esp in ESPECIES:
        plantados = [e for e in eventos if e["especie"] == esp["nome"]]
        achados = sum(1 for i, e in enumerate(eventos)
                      if e["especie"] == esp["nome"] and i in usados)
        por_especie.append({"especie": esp["nome"], "hz": esp["hz"],
                            "plantados": len(plantados), "detectados": achados})

    return {
        "agente": "ara966", "nome": "Bioacústica", "simulacao_rotulada": True,
        "aviso": AVISO, "params": p, "bandas_hz": BANDAS_HZ,
        "grade": [[round(v, 3) for v in linha] for linha in grade],
        "eventos_plantados": eventos, "deteccoes": deteccoes,
        "resumo": {
            "plantados": len(eventos), "deteccoes": len(deteccoes),
            "acertos": acertos, "falsos_alarmes": falsos, "perdidos": perdidos,
            "precisao": round(precisao, 3), "revocacao": round(revocacao, 3),
            "aci_brinquedo": round(aci, 3), "adi_brinquedo": round(adi, 3),
            "bi_brinquedo": round(bi, 3),
        },
        "por_especie": por_especie,
    }


def grafico_svg(resultado: dict | None = None) -> str:
    """Espectrograma tempo×frequência em SVG, determinístico byte a byte."""
    r = resultado or analisar()
    grade, bandas = r["grade"], r["bandas_hz"]
    dur = len(grade)
    L, A, mx, my = 820, 460, 70, 56
    gw, gh = L - mx - 24, A - my - 64
    cw, ch = gw / dur, gh / len(bandas)

    def cor(v: float) -> str:  # palha -> âmbar -> verde-mata escuro
        if v < 0.35:
            t = v / 0.35
            rgb = (232 - 60 * t, 220 - 70 * t, 178 - 90 * t)
        else:
            t = (v - 0.35) / 0.65
            rgb = (172 - 140 * t, 150 - 60 * t, 88 - 40 * t)
        return "#%02x%02x%02x" % tuple(int(c) for c in rgb)

    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{L}" height="{A}" '
              f'viewBox="0 0 {L} {A}" font-family="Georgia,serif">',
              f'<rect width="{L}" height="{A}" fill="#f3ecd9"/>',
              f'<text x="{mx}" y="32" font-size="21" fill="#2e4630">'
              f'ARA 966 · Bioacústica — espectrograma simulado</text>',
              f'<text x="{mx}" y="50" font-size="12" fill="#6b5a3e">'
              f'tempo × frequência · espécies fictícias · seed {r["params"]["seed"]} · '
              f'limiar {r["params"]["limiar"]:.2f} · simulação rotulada</text>']
    for b, hz in enumerate(bandas):  # banda aguda no topo
        y = my + (len(bandas) - 1 - b) * ch
        partes.append(f'<text x="{mx - 8}" y="{y + ch / 2 + 4:.1f}" font-size="11" '
                      f'text-anchor="end" fill="#4a3d28">{hz}</text>')
        for t in range(dur):
            partes.append(f'<rect x="{mx + t * cw:.1f}" y="{y:.1f}" '
                          f'width="{cw + 0.6:.1f}" height="{ch - 1:.1f}" '
                          f'fill="{cor(grade[t][b])}"/>')
    for e in r["eventos_plantados"]:  # marca do evento plantado
        x = mx + (e["t_s"] + 0.5) * cw
        y = my + (len(bandas) - 1 - e["banda"]) * ch + ch / 2
        partes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="none" '
                      f'stroke="#8c2f1b" stroke-width="1.6"/>')
    for t in range(0, dur + 1, 10):
        partes.append(f'<text x="{mx + t * cw:.1f}" y="{my + gh + 18}" font-size="11" '
                      f'text-anchor="middle" fill="#4a3d28">{t}s</text>')
    s = r["resumo"]
    partes.append(f'<text x="{mx}" y="{A - 14}" font-size="12" fill="#2e4630">'
                  f'plantados {s["plantados"]} · detecções {s["deteccoes"]} · '
                  f'precisão {s["precisao"]:.2f} · revocação {s["revocacao"]:.2f} · '
                  f'círculo vermelho = evento plantado (fictício)</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
