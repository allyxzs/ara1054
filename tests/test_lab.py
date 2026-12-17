import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from lab_residuos.core import chart_svg, demo_scenario, simulate
from lab_residuos.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestSimulate(unittest.TestCase):
    def test_diversion_arithmetic(self):
        r = simulate({"generation_t_day": 100, "recycling_pct": 30,
                      "compost_pct": 20, "reuse_pct": 0, "years": 1, "growth_pct": 0})
        y = r["years"][0]
        self.assertAlmostEqual(y["generated_t"], 36500)
        self.assertAlmostEqual(y["diverted_t"], 18250)
        self.assertAlmostEqual(y["landfill_t"], 18250)
        self.assertAlmostEqual(r["summary"]["diversion_pct"], 50)
        self.assertAlmostEqual(r["summary"]["co2e_avoided_t"], 18250 * 0.45)

    def test_growth_and_cumulative(self):
        r = simulate({"generation_t_day": 100, "recycling_pct": 50,
                      "years": 3, "growth_pct": 10})
        gens = [y["generated_t"] for y in r["years"]]
        self.assertLess(gens[0], gens[1])
        self.assertLess(gens[1], gens[2])
        self.assertAlmostEqual(
            r["years"][-1]["cumulative_avoided_t"], r["summary"]["avoided_t"])

    def test_demo_deterministic(self):
        a, b = simulate(demo_scenario()), simulate(demo_scenario())
        self.assertEqual(a, b)
        self.assertEqual(len(a["years"]), 10)
        self.assertEqual(a["summary"]["diversion_pct"], 65)
        self.assertGreater(a["summary"]["avoided_t"], 250_000)

    def test_rejects_invalid(self):
        for bad in [
            {"generation_t_day": 0},
            {"generation_t_day": 100, "recycling_pct": 80, "compost_pct": 30},
            {"generation_t_day": 100, "years": 0},
            {"generation_t_day": 100, "recycling_pct": -1},
            {"recycling_pct": 10},
            "nope",
        ]:
            with self.assertRaises(ValueError, msg=str(bad)):
                simulate(bad)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "cenario.json"), encoding="utf-8") as f:
            r = simulate(json.load(f))
        self.assertEqual(r["summary"]["diversion_pct"], 55)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertTrue(chart_svg().startswith("<svg"))
        self.assertIn("ARA 1054", chart_svg())


class TestTrilingual(unittest.TestCase):
    def keys_of(self, block):
        return sorted(re.findall(r'"([a-z_]+)":', block))

    def test_page_same_keys_en_default_saved(self):
        self.assertIn('localStorage.getItem("ara1054-lang")', PAGE)
        self.assertIn('||"en"', PAGE)
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        en = PAGE.split('"en":{')[1].split('"pt":{')[0]
        pt = PAGE.split('"pt":{')[1].split('"es":{')[0]
        es = PAGE.split('"es":{')[1].split("};")[0]
        self.assertGreater(len(self.keys_of(en)), 15)
        self.assertEqual(self.keys_of(en), self.keys_of(pt))
        self.assertEqual(self.keys_of(en), self.keys_of(es))

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                txt = f.read()
            self.assertIn("README.pt-BR.md", txt, name)
            self.assertIn("README.es.md", txt, name)
            self.assertIn("assets/demo.gif", txt, name)


if __name__ == "__main__":
    unittest.main()
