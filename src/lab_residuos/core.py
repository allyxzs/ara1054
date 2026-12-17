"""Waste Lab core: transparent year-by-year scenario projection.

Diverted = recycling + composting + reuse shares of generated waste.
Landfill avoided is measured against burying everything generated.
CO2e uses a fixed illustrative factor, stated everywhere it appears.
"""

CO2E_PER_DIVERTED_T = 0.45  # illustrative t CO2e per diverted tonne
REFERENCE_YEAR = 2026


def _num(scenario, key, default=None):
    value = scenario.get(key, default)
    if value is None or isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key} must be a number")
    return float(value)


def validate(scenario):
    if not isinstance(scenario, dict):
        raise ValueError("scenario must be a JSON object")
    s = {
        "generation_t_day": _num(scenario, "generation_t_day"),
        "recycling_pct": _num(scenario, "recycling_pct", 0),
        "compost_pct": _num(scenario, "compost_pct", 0),
        "reuse_pct": _num(scenario, "reuse_pct", 0),
        "years": int(_num(scenario, "years", 10)),
        "growth_pct": _num(scenario, "growth_pct", 0),
    }
    if not (0 < s["generation_t_day"] <= 100_000):
        raise ValueError("generation_t_day out of range")
    for key in ("recycling_pct", "compost_pct", "reuse_pct"):
        if not (0 <= s[key] <= 100):
            raise ValueError(f"{key} must be 0..100")
    total_pct = s["recycling_pct"] + s["compost_pct"] + s["reuse_pct"]
    if total_pct > 95:
        raise ValueError("recycling+compost+reuse must sum to at most 95")
    if not (1 <= s["years"] <= 30):
        raise ValueError("years must be 1..30")
    if not (-10 <= s["growth_pct"] <= 20):
        raise ValueError("growth_pct must be -10..20")
    return s


def simulate(scenario):
    s = validate(scenario)
    diversion = (s["recycling_pct"] + s["compost_pct"] + s["reuse_pct"]) / 100.0
    years = []
    generated_total = diverted_total = landfill_total = 0.0
    for i in range(s["years"]):
        daily = s["generation_t_day"] * (1 + s["growth_pct"] / 100.0) ** i
        generated = daily * 365
        diverted = generated * diversion
        landfill = generated - diverted
        generated_total += generated
        diverted_total += diverted
        landfill_total += landfill
        years.append({
            "year": REFERENCE_YEAR + 1 + i,
            "generated_t": round(generated, 2),
            "diverted_t": round(diverted, 2),
            "landfill_t": round(landfill, 2),
            "cumulative_avoided_t": round(diverted_total, 2),
        })
    return {
        "scenario": s,
        "years": years,
        "summary": {
            "generated_t": round(generated_total, 2),
            "diverted_t": round(diverted_total, 2),
            "landfill_t": round(landfill_total, 2),
            "avoided_t": round(diverted_total, 2),
            "diversion_pct": round(diversion * 100, 2),
            "co2e_avoided_t": round(diverted_total * CO2E_PER_DIVERTED_T, 2),
            "co2e_factor": CO2E_PER_DIVERTED_T,
        },
    }


def demo_scenario():
    return {
        "generation_t_day": 120,
        "recycling_pct": 35,
        "compost_pct": 20,
        "reuse_pct": 10,
        "years": 10,
        "growth_pct": 1.5,
    }


def chart_svg(scenario=None):
    result = simulate(scenario or demo_scenario())
    years = result["years"]
    max_gen = max(y["generated_t"] for y in years) or 1
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Diverted vs landfill per year">',
        '<rect width="880" height="460" fill="#120a24"/>',
        '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#f3efff">'
        'ARA 1054 — Diverted (violet) vs landfill (pink), t/year</text>',
    ]
    slot = 800 / len(years)
    for i, y in enumerate(years):
        x = 40 + i * slot
        div_h = y["diverted_t"] / max_gen * 300
        land_h = y["landfill_t"] / max_gen * 300
        parts.append(
            f'<rect x="{x + 6:.1f}" y="{400 - div_h:.1f}" width="{slot - 14:.1f}" '
            f'height="{div_h:.1f}" rx="6" fill="#a78bfa"/>'
        )
        parts.append(
            f'<rect x="{x + 6:.1f}" y="{400 - div_h - land_h:.1f}" width="{slot - 14:.1f}" '
            f'height="{land_h:.1f}" rx="6" fill="#f472b6"/>'
        )
        parts.append(
            f'<text x="{x + slot / 2:.1f}" y="428" font-family="monospace" font-size="14" '
            f'fill="#c4b5e8" text-anchor="middle">{y["year"]}</text>'
        )
    parts.append("</svg>\n")
    return "\n".join(parts)
