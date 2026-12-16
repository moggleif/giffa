"""K41: llms.txt pekar en AI-chatt på ärendena och på projektets andra sajter."""

import unittest

from tests.test_sidor import SAJT
from webbplats.llms import llms
from webbplats.mall import webbplatsen


class Llms(unittest.TestCase):
    def test_borjar_som_llmstxt_med_rubrik_och_sammanfattning(self):
        rader = llms(SAJT).splitlines()
        self.assertEqual(rader[0], "# Giffå")
        self.assertTrue(rader[2].startswith("> "))

    def test_pekar_pa_arendena_och_deras_format_i_repot(self):
        text = llms(SAJT)
        self.assertIn("(https://agare.github.io/giffa/arenden.json)", text)
        self.assertIn("(https://github.com/agare/giffa/blob/main/bevakning/README.md)", text)

    def test_varje_annan_sajt_med_sin_llmstxt_och_sitt_repo(self):
        text = llms(SAJT)
        for namn in ("kungsbackakommun", "regionhalland", "politik"):
            self.assertIn(f"(https://agare.github.io/{namn}/llms.txt)", text)
            self.assertIn(f"Repo: https://github.com/agare/{namn}\n", text)

    def test_hur_man_klonar_och_soker(self):
        text = llms(SAJT)
        self.assertIn("git clone --depth 1 https://github.com/agare/kungsbackakommun\n", text)
        self.assertIn("`data/<kommun>/<organ>/<år>/<datum>/`", text)

    def test_ber_om_kallan(self):
        self.assertIn("Ange källan till\nvarje uppgift", llms(SAJT))


class Webbplatsen(unittest.TestCase):
    def test_pages_adressen_ur_repot(self):
        self.assertEqual(webbplatsen("https://github.com/Agare/giffa"), "https://agare.github.io/giffa/")


if __name__ == "__main__":
    unittest.main()
