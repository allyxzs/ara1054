import argparse
import json
import sys
from .core import chart_svg, demo_scenario, simulate
from .server import serve

TITLES = {"en": "ARA 1054 — Waste Lab (demo, 2026-12-17)",
          "pt": "ARA 1054 — Laboratório de Resíduos (demo, 2026-12-17)",
          "es": "ARA 1054 — Laboratorio de Residuos (demo, 2026-12-17)"}


def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    s = result["scenario"]
    print(f"scenario {s['generation_t_day']:.0f} t/day · recycling {s['recycling_pct']:.0f}% "
          f"compost {s['compost_pct']:.0f}% reuse {s['reuse_pct']:.0f}% · "
          f"{s['years']} years · growth {s['growth_pct']:.1f}%/year")
    for y in result["years"]:
        print(f"- {y['year']} generated {y['generated_t']:>10,.0f} t  "
              f"diverted {y['diverted_t']:>10,.0f} t  landfill {y['landfill_t']:>10,.0f} t  "
              f"cumulative avoided {y['cumulative_avoided_t']:>10,.0f} t")
    m = result["summary"]
    print(f"total avoided {m['avoided_t']:,.0f} t · diversion {m['diversion_pct']:.0f}% · "
          f"landfill {m['landfill_t']:,.0f} t · est. CO2e avoided {m['co2e_avoided_t']:,.0f} t")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1054 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1054")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "simulate", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(simulate(demo_scenario()), a.lang)
            return 0
        if a.cmd == "simulate":
            if not a.arg:
                print("usage: ara1054 simulate exemplo/cenario.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                show(simulate(json.load(f)), a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
            return 0
        if a.cmd == "serve":
            serve()
            return 0
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 2
