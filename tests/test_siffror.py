"""K43: ärendets Siffror läses enligt formatet och ritas som ett diagram med en tabell."""

import unittest

from webbplats.diagram import Skala, diagram, sammanhangande, steg
from webbplats.siffror import Varde, siffror

KALLA = "[Årsredovisning s. 3](https://example.org/ar#sida-3)"


def rad(ar: int, matt: str, varde: str, *resten: str) -> str:
    return " · ".join([f"- {ar}", matt, varde, KALLA, *resten])


class LasaSiffror(unittest.TestCase):
    def test_en_rad_blir_ett_varde_med_kalla_och_anmarkning(self):
        (v,) = siffror([rad(2023, "Sjukfrånvaro", "9,5 %", "Två värden i källan")])
        self.assertEqual(
            v, Varde(2023, "Sjukfrånvaro", 9.5, "%", "Årsredovisning s. 3", "https://example.org/ar#sida-3",
                     "Två värden i källan"))

    def test_heltal_utan_decimal(self):
        self.assertEqual(siffror([rad(2025, "Sjukfrånvaro", "9 %")])[0].tal, 9.0)

    def test_fel_stoppar_bygget(self):
        for fel in (
            [rad(2025, "Sjukfrånvaro", "nio %")],
            [rad(25, "Sjukfrånvaro", "9,5%")],
            ["- 2025 · Sjukfrånvaro · 9 % · https://example.org"],
            [rad(2025, "Sjukfrånvaro", "9 %"), rad(2025, "Sjukfrånvaro", "8 %")],
            [rad(2025, matt, "9 %") for matt in "ABCD"],
            [rad(2025, "Anställda", "1 457 anställda")],
        ):
            with self.subTest(fel=fel), self.assertRaises(ValueError):
                siffror(fel)


class RitaDiagram(unittest.TestCase):
    def varden(self) -> list[Varde]:
        return siffror([rad(2020, "A", "10 %"), rad(2021, "A", "12 %"), rad(2023, "A", "6 %"),
                        rad(2021, "B", "21 %")])

    def test_ett_saknat_ar_bryter_linjen(self):
        bitar = sammanhangande([v for v in self.varden() if v.matt == "A"])
        self.assertEqual([[v.ar for v in bit] for bit in bitar], [[2020, 2021], [2023]])

    def test_skalan_borjar_pa_noll_och_slutar_pa_narmaste_femtal_over(self):
        skala = Skala(self.varden())
        self.assertEqual(skala.tak, 25)
        self.assertEqual(skala.y(0), 300 - 34)
        self.assertEqual(skala.y(25), 14)
        self.assertEqual((skala.x(2020), skala.x(2023)), (58, 640 - 22))

    def test_anmarkningen_star_i_punktens_titel(self):
        (v,) = siffror([rad(2023, "A", "9 %", "Nytt räknesätt")])
        self.assertIn("<h3>%</h3>", diagram([v]))
        self.assertIn("<title>2023 A: 9\u00a0%. Nytt räknesätt</title>", diagram([v]))

    def test_varje_matt_har_egen_form_och_varje_varde_sin_kalla(self):
        html = diagram(self.varden())
        self.assertEqual(html.count("<polyline"), 1)
        self.assertEqual(html.count("<circle"), 4)
        self.assertEqual(html.count("<rect"), 2)
        self.assertEqual(html.count('href="https://example.org/ar#sida-3"'), 4)
        self.assertIn("<td>12\u00a0%</td>", html)

    def test_varje_enhet_far_ett_eget_diagram_med_rubrik(self):
        html = diagram(siffror([rad(2024, "A", "9 % av arbetstiden"), rad(2024, "B", "1457 anställda")]))
        self.assertEqual(html.count("<figure"), 2)
        self.assertIn("<h3>Anställda</h3>", html)
        self.assertIn("<td>1\u00a0457\u00a0anställda</td>", html)

    def test_skalan_steg_ar_1_2_eller_5_gange_tiopotens(self):
        self.assertEqual([steg(t) for t in (4, 10.5, 21.8, 41, 1602, 120000)], [1, 5, 5, 10, 500, 50000])

    def test_inga_siffror_ger_inget_avsnitt(self):
        self.assertEqual(diagram([]), "")


if __name__ == "__main__":
    unittest.main()
