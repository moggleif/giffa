"""Krav: K43 i KRAV.md, beslut 0024. Test: tests/test_siffror.py.

Läser ärendets avsnitt Siffror: ett värde per rad med år, mått, värde,
källa och en valfri anmärkning, i samma enhet.
"""

import re
from dataclasses import dataclass

from webbplats.rad import lank, poster

MATT = 3
VARDE = re.compile(r"(\d+(?:,\d+)?) (\S+)")


@dataclass(frozen=True)
class Varde:
    ar: int
    matt: str
    tal: float
    enhet: str
    kalla: str
    lank: str
    anmarkning: str = ""


def siffror(rader: list[str]) -> list[Varde]:
    varden = [varde(rad) for rad in rader]
    if len({v.enhet for v in varden}) > 1:
        raise ValueError("siffrorna har olika enheter")
    if len({v.matt for v in varden}) > MATT:
        raise ValueError(f"fler än {MATT} mått går inte att skilja åt i diagrammet")
    if len({(v.ar, v.matt) for v in varden}) < len(varden):
        raise ValueError("ett mått har två värden samma år")
    return varden


def varde(rad: str) -> Varde:
    ar, matt, text, kalla, *anmarkning = poster(rad, 4, 5)
    if not ar.isdigit() or not (traff := VARDE.fullmatch(text)):
        raise ValueError(f"år eller värde följer inte formatet: {rad}")
    tal = float(traff.group(1).replace(",", "."))
    return Varde(int(ar), matt, tal, traff.group(2), *lank(kalla, rad), *anmarkning)
