"""K41: alla ärenden som data i arenden.json."""

import json
import unittest
from dataclasses import replace

from tests.test_sidor import SAJT, arende, paverkbart
from webbplats.arendeindex import arendeindex


def forsta(a: object) -> dict:
    return json.loads(arendeindex(SAJT, [a]))["arenden"][0]


class Arendeindex(unittest.TestCase):
    def test_byggtiden(self):
        self.assertEqual(json.loads(arendeindex(SAJT, []))["byggd"], "2026-11-10T06:00:00+00:00")

    def test_falten_orterna_och_foreningarna_som_orterna_hor_till(self):
        post = forsta(replace(arende("pågår"), kallas=("Stråket",)))
        self.assertEqual(post["rubrik"], "Ny förskola")
        self.assertEqual(post["status"], "pågår")
        self.assertEqual(post["orter"], ["Åsa", "Fjärås"])
        self.assertEqual(post["foreningar"], ["Förening Åsa"])
        self.assertEqual(post["kallas"], ["Stråket"])
        self.assertEqual(post["sida"], "arende/a.html")
        self.assertEqual(post["fil"], "https://github.com/agare/giffa/blob/main/bevakning/ks/a.md")

    def test_handelserna_och_tillfallena_med_steg_och_kalla(self):
        post = forsta(paverkbart("p"))
        self.assertEqual(post["handelser"][0]["steg"], "beslut")
        self.assertIn("lank", post["handelser"][0])
        tillfallen = [(t["datum"], t["steg"], t["lank"]) for t in post["tycka_till"]]
        self.assertIn(("2026-11-24", "vantas", "https://example.org/c"), tillfallen)


if __name__ == "__main__":
    unittest.main()
