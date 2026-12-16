"""Krav: K43 i KRAV.md, beslut 0024. Test: tests/test_siffror.py.

Ärendets Siffror som ett linjediagram i SVG, utan skript, och under det
en tabell med varje värde och dess källa.
"""

from html import escape

from webbplats.siffror import Varde, enheter

BREDD, HOJD, VANSTER, HOGER, TOPP, BOTTEN = 640, 300, 58, 22, 14, 34
STRECK = ("", ' stroke-dasharray="6 4"', ' stroke-dasharray="2 3"')


def diagram(varden: list[Varde]) -> str:
    if not varden:
        return ""
    grupper = enheter(varden)
    figurer = "".join(
        (f"<h3>{escape(enhet[:1].upper() + enhet[1:])}</h3>" if len(grupper) > 1 else "") + figur([v for v in varden if v.enhet == enhet])
        for enhet in grupper
    )
    return f"<h2>Siffror</h2>{figurer}{tabell(varden)}"


def figur(varden: list[Varde]) -> str:
    matt = list(dict.fromkeys(v.matt for v in varden))
    skala = Skala(varden)
    serier = "".join(serie(i, [v for v in varden if v.matt == m], skala) for i, m in enumerate(matt))
    return (
        f'<figure class="siffror"><svg viewBox="0 0 {BREDD} {HOJD}" role="img" '
        f'aria-label="{escape(", ".join(matt))} år för år">{skala.axlar()}{serier}</svg>'
        f"<figcaption>{forklaring(matt)}</figcaption></figure>"
    )


class Skala:
    def __init__(self, varden: list[Varde]):
        self.forsta = min(v.ar for v in varden)
        self.sista = max(v.ar for v in varden)
        self.steg = steg(max(v.tal for v in varden))
        self.tak = -(-max(v.tal for v in varden) // self.steg) * self.steg
        self.enhet = "\u00a0%" if varden[0].enhet.startswith("%") else ""

    def x(self, ar: int) -> float:
        steg = (BREDD - VANSTER - HOGER) / max(1, self.sista - self.forsta)
        return round(VANSTER + (ar - self.forsta) * steg, 1)

    def y(self, tal: float) -> float:
        return round(HOJD - BOTTEN - tal / self.tak * (HOJD - TOPP - BOTTEN), 1)

    def axlar(self) -> str:
        nivaer = range(0, int(self.tak) + 1, int(self.steg))
        return "".join(self.niva(n) for n in nivaer) + "".join(
            f'<text class="ar" x="{self.x(ar)}" y="{HOJD - 10}">{ar}</text>'
            for ar in range(self.sista, self.forsta - 1, -1 - (self.sista - self.forsta > 8))
        )

    def niva(self, tal: int) -> str:
        y = self.y(tal)
        return (
            f'<line class="niva" x1="{VANSTER}" x2="{BREDD - HOGER}" y1="{y}" y2="{y}"/>'
            f'<text class="niva" x="{VANSTER - 6}" y="{y + 5}">{siffra(tal)}{self.enhet}</text>'
        )


def steg(storsta: float) -> int:
    for kandidat in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000):
        if storsta / kandidat <= 5:
            return kandidat
    raise ValueError(f"värdet {storsta} är för stort för diagrammet")


def serie(index: int, varden: list[Varde], skala: Skala) -> str:
    linjer = "".join(
        f'<polyline points="{" ".join(f"{skala.x(v.ar)},{skala.y(v.tal)}" for v in bit)}"{STRECK[index]}/>'
        for bit in sammanhangande(varden) if len(bit) > 1
    )
    punkter = "".join(punkt(index, skala, v) for v in varden)
    return f'<g class="serie serie-{index}">{linjer}{punkter}</g>'


def sammanhangande(varden: list[Varde]) -> list[list[Varde]]:
    bitar: list[list[Varde]] = []
    for v in sorted(varden, key=lambda v: v.ar):
        if bitar and bitar[-1][-1].ar == v.ar - 1:
            bitar[-1].append(v)
        else:
            bitar.append([v])
    return bitar


def punkt(index: int, skala: Skala, v: Varde) -> str:
    titel = f"{v.ar} {v.matt}: {tal(v)}" + (f". {v.anmarkning}" if v.anmarkning else "")
    return (
        f'<g transform="translate({skala.x(v.ar)} {skala.y(v.tal)})">{symbol(index)}'
        f"<title>{escape(titel)}</title></g>"
    )


def forklaring(matt: list[str]) -> str:
    return "".join(
        f'<span class="serie serie-{i}"><svg viewBox="-16 -8 32 16" width="2em" height="1em" '
        f'aria-hidden="true"><line x1="-12" x2="12" y1="0" y2="0"{STRECK[i]}/>'
        f"{symbol(i)}</svg>{escape(m)}</span>"
        for i, m in enumerate(matt)
    )


def symbol(index: int) -> str:
    return ('<circle r="4"/>', '<rect x="-4" y="-4" width="8" height="8"/>',
            '<polygon points="0,-5 5,4 -5,4"/>')[index]


def tabell(varden: list[Varde]) -> str:
    rader = "".join(
        f"<tr><td>{v.ar}</td><td>{escape(v.matt)}</td><td>{escape(tal(v))}</td>"
        f'<td><a href="{escape(v.lank)}">{escape(v.kalla)}</a></td><td>{escape(v.anmarkning)}</td></tr>'
        for v in sorted(varden, key=lambda v: (v.matt, -v.ar))
    )
    return (
        "<details><summary>Siffrorna och källorna</summary><table class=\"siffror\">"
        "<thead><tr><th>År</th><th>Mått</th><th>Värde</th><th>Källa</th><th>Anmärkning</th></tr></thead>"
        f"<tbody>{rader}</tbody></table></details>"
    )


def tal(v: Varde) -> str:
    return f"{siffra(v.tal)}\u00a0{v.enhet}"


def siffra(tal: float) -> str:
    return f"{tal:,.10g}".replace(",", "\u00a0").replace(".", ",")
