"""Krav: K43 i KRAV.md, beslut 0024. Test: tests/test_siffror.py.

Ärendets Siffror som ett linjediagram i SVG, utan skript, och under det
en tabell med varje värde och dess källa. Ett år utan värde bryter
linjen. Måtten skiljs med färg, punktform och streckning.
"""

from html import escape

from webbplats.siffror import Varde

BREDD, HOJD, VANSTER, HOGER, TOPP, BOTTEN = 640, 300, 58, 22, 14, 34
FORMER = ("circle", "rect", "polygon")
STRECK = ("", ' stroke-dasharray="6 4"', ' stroke-dasharray="2 3"')


def diagram(varden: list[Varde]) -> str:
    if not varden:
        return ""
    matt = list(dict.fromkeys(v.matt for v in varden))
    skala = Skala(varden)
    serier = "".join(serie(i, [v for v in varden if v.matt == m], skala) for i, m in enumerate(matt))
    return (
        f'<h2>Siffror</h2><figure class="siffror"><svg viewBox="0 0 {BREDD} {HOJD}" role="img" '
        f'aria-label="{escape(", ".join(matt))} år för år">{skala.axlar()}{serier}</svg>'
        f"<figcaption>{forklaring(matt)}</figcaption></figure>{tabell(varden)}"
    )


class Skala:
    def __init__(self, varden: list[Varde]):
        self.forsta = min(v.ar for v in varden)
        self.sista = max(v.ar for v in varden)
        self.tak = max(5, -(-max(v.tal for v in varden) // 5) * 5)
        self.enhet = varden[0].enhet

    def x(self, ar: int) -> float:
        steg = (BREDD - VANSTER - HOGER) / max(1, self.sista - self.forsta)
        return round(VANSTER + (ar - self.forsta) * steg, 1)

    def y(self, tal: float) -> float:
        return round(HOJD - BOTTEN - tal / self.tak * (HOJD - TOPP - BOTTEN), 1)

    def axlar(self) -> str:
        nivaer = range(0, int(self.tak) + 1, max(1, int(self.tak) // 5))
        return "".join(self.niva(n) for n in nivaer) + "".join(
            f'<text class="ar" x="{self.x(ar)}" y="{HOJD - 10}">{ar}</text>'
            for ar in range(self.forsta, self.sista + 1, 1 + (self.sista - self.forsta > 8))
        )

    def niva(self, tal: int) -> str:
        y = self.y(tal)
        return (
            f'<line class="niva" x1="{VANSTER}" x2="{BREDD - HOGER}" y1="{y}" y2="{y}"/>'
            f'<text class="niva" x="{VANSTER - 6}" y="{y + 5}">{tal} {escape(self.enhet)}</text>'
        )


def serie(index: int, varden: list[Varde], skala: Skala) -> str:
    linjer = "".join(
        f'<polyline points="{" ".join(f"{skala.x(v.ar)},{skala.y(v.tal)}" for v in bit)}"{STRECK[index % 3]}/>'
        for bit in sammanhangande(varden)
    )
    punkter = "".join(punkt(index, skala.x(v.ar), skala.y(v.tal), v) for v in varden)
    return f'<g class="serie serie-{index % 3}">{linjer}{punkter}</g>'


def sammanhangande(varden: list[Varde]) -> list[list[Varde]]:
    bitar: list[list[Varde]] = []
    for v in sorted(varden, key=lambda v: v.ar):
        if bitar and bitar[-1][-1].ar == v.ar - 1:
            bitar[-1].append(v)
        else:
            bitar.append([v])
    return bitar


def punkt(index: int, x: float, y: float, v: Varde) -> str:
    titel = f"<title>{v.ar} {escape(v.matt)}: {tal(v)}</title>"
    if FORMER[index % 3] == "circle":
        return f'<circle cx="{x}" cy="{y}" r="4">{titel}</circle>'
    if FORMER[index % 3] == "rect":
        return f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8">{titel}</rect>'
    return f'<polygon points="{x},{y - 5} {x + 5},{y + 4} {x - 5},{y + 4}">{titel}</polygon>'


def forklaring(matt: list[str]) -> str:
    return "".join(
        f'<span class="serie serie-{i % 3}"><svg viewBox="-12 -6 24 12" width="2em" height="1em" '
        f'aria-hidden="true"><line x1="-12" x2="12" y1="0" y2="0"{STRECK[i % 3]}/>'
        f"{symbol(i)}</svg>{escape(m)}</span>"
        for i, m in enumerate(matt)
    )


def symbol(index: int) -> str:
    return ('<circle r="3"/>', '<rect x="-3" y="-3" width="6" height="6"/>',
            '<polygon points="0,-4 4,3 -4,3"/>')[index % 3]


def tabell(varden: list[Varde]) -> str:
    rader = "".join(
        f"<tr><td>{v.ar}</td><td>{escape(v.matt)}</td><td>{tal(v)}</td>"
        f'<td><a href="{escape(v.lank)}">{escape(v.kalla)}</a></td><td>{escape(v.anmarkning)}</td></tr>'
        for v in sorted(varden, key=lambda v: (v.matt, -v.ar))
    )
    return (
        "<details><summary>Siffrorna och källorna</summary><table class=\"siffror\">"
        "<thead><tr><th>År</th><th>Mått</th><th>Värde</th><th>Källa</th><th>Anmärkning</th></tr></thead>"
        f"<tbody>{rader}</tbody></table></details>"
    )


def tal(v: Varde) -> str:
    return f"{v.tal:g}".replace(".", ",") + f"\u00a0{v.enhet}"
