"""K42: sidan Fråga en AI, med länken och frågorna att kopiera."""

import re
import unittest

from tests.test_sidor import SAJT
from webbplats.fraga_ai import fraga_ai

LLMS = "https://agare.github.io/giffa/llms.txt"


class FragaAi(unittest.TestCase):
    def test_lanken_forst_att_kopiera(self):
        html = fraga_ai(SAJT)
        forsta = re.search(r'<div class="kopierbar"><p>([^<]+)</p>', html)
        self.assertEqual(forsta.group(1), LLMS)

    def test_varje_fraga_borjar_med_lanken_och_ber_om_kallan(self):
        fragor = re.findall(r'<div class="kopierbar"><p>([^<]+)</p>', fraga_ai(SAJT))[1:]
        self.assertEqual(len(fragor), 6)
        for fraga in fragor:
            self.assertTrue(fraga.startswith(f"Läs {LLMS}. "), fraga)
            self.assertTrue(fraga.endswith("länka källan till varje uppgift."), fraga)

    def test_knappen_doljs_tills_skriptet_visar_den(self):
        html = fraga_ai(SAJT)
        self.assertIn('<button type="button" data-kopiera hidden>Kopiera</button>', html)
        self.assertIn('<script src="kopiera.js" defer></script>', html)

    def test_under_om_i_menyn_och_markerad(self):
        self.assertIn(
            '<details><summary>Om</summary><ul><li><a href="bevakar.html">Vad vi bevakar</a></li>'
            '<li><a href="fraga-ai.html" aria-current="page">Fråga en AI</a></li></ul></details>',
            fraga_ai(SAJT),
        )

    def test_sidfoten_lankar_llmstxt(self):
        self.assertIn(f'För AI-chattar: <a href="{LLMS}">llms.txt</a>.', fraga_ai(SAJT))


if __name__ == "__main__":
    unittest.main()
