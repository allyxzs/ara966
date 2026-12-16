"""CLI do ARA 966: demo, analisar, grafico, serve."""
from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import AVISO, PARAMS_DEMO, analisar, grafico_svg
from .server import PORTA_PADRAO, servir


def imprimir(r: dict) -> None:
    p, s = r["params"], r["resumo"]
    print("ARA 966 — Bioacústica (gravador de campo na mata)")
    print(AVISO)
    print()
    print(f"params: seed={p['seed']} duracao_s={p['duracao_s']} "
          f"limiar={p['limiar']:.2f} chuva={p['chuva']:.2f} vento={p['vento']:.2f} "
          f"data_referencia={p['data_referencia']}")
    print(f"plantados: {s['plantados']}")
    print(f"deteccoes: {s['deteccoes']}")
    print(f"acertos: {s['acertos']}")
    print(f"falsos_alarmes: {s['falsos_alarmes']}")
    print(f"perdidos: {s['perdidos']}")
    print(f"precisao: {s['precisao']:.3f}")
    print(f"revocacao: {s['revocacao']:.3f}")
    print(f"aci_brinquedo: {s['aci_brinquedo']:.3f}")
    print(f"adi_brinquedo: {s['adi_brinquedo']:.3f}")
    print(f"bi_brinquedo: {s['bi_brinquedo']:.3f}")
    print()
    print("por espécie fictícia (plantados -> detectados):")
    for e in r["por_especie"]:
        print(f"  {e['especie']} [{e['hz']} Hz]: {e['plantados']} -> {e['detectados']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ara966",
        description="ARA 966 — Bioacústica. Paisagem sonora procedural simulada "
                    "e rotulada, detector de limiar e índices de brinquedo. Sem rede.")
    parser.add_argument("--version", action="version", version=f"ara966 {__version__}")
    sub = parser.add_subparsers(dest="comando")
    sub.add_parser("demo", help="mata simulada da demo (seed 966, 60 s)")
    p_an = sub.add_parser("analisar", help="analisa parâmetros de um JSON e/ou flags")
    p_an.add_argument("arquivo", nargs="?", help="JSON de parâmetros (veja exemplo/paisagem.json)")
    p_an.add_argument("--seed", type=int, default=None)
    p_an.add_argument("--duracao-s", type=int, default=None)
    p_an.add_argument("--limiar", type=float, default=None)
    p_an.add_argument("--chuva", type=float, default=None)
    p_an.add_argument("--vento", type=float, default=None)
    p_graf = sub.add_parser("grafico", help="espectrograma SVG da demo")
    p_graf.add_argument("arquivo", nargs="?", help="arquivo de saída (padrão: stdout)")
    p_serve = sub.add_parser("serve", help=f"gravador web em 127.0.0.1:{PORTA_PADRAO}")
    p_serve.add_argument("--porta", type=int, default=PORTA_PADRAO)
    args = parser.parse_args(argv)
    try:
        if args.comando is None:
            parser.print_help()
            return 0
        if args.comando == "demo":
            imprimir(analisar(PARAMS_DEMO))
        elif args.comando == "analisar":
            params: dict = {}
            if args.arquivo:
                with open(args.arquivo, encoding="utf-8") as f:
                    params = json.load(f)
                if not isinstance(params, dict):
                    raise ValueError("arquivo precisa conter um objeto JSON")
            for campo in ("seed", "duracao_s", "limiar", "chuva", "vento"):
                valor = getattr(args, campo)
                if valor is not None:
                    params[campo] = valor
            imprimir(analisar(params))
        elif args.comando == "grafico":
            svg = grafico_svg()
            if args.arquivo:
                with open(args.arquivo, "w", encoding="utf-8") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif args.comando == "serve":
            servir(args.porta)
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
