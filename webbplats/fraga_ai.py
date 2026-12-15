"""Krav: K42 i KRAV.md, beslut 0023. Test: tests/test_fraga_ai.py.

Sidan Fråga en AI: länken att ge en AI-chatt och färdiga frågor att
kopiera, för den som bor i området och för den som är förtroendevald.
"""

from html import escape

from webbplats.mall import Sajt, sida, webbplatsen

SIDA = "fraga-ai.html"

SA_GOR_DU = (
    "<ol><li>Öppna en AI-chatt, som ChatGPT, Claude, Copilot eller Gemini.</li>"
    "<li>Kopiera en fråga nedan, byt det som står inom hakparentes och skicka.</li>"
    "<li>Fråga vidare med egna ord. Klicka på källan innan du litar på något viktigt.</li></ol>"
)

FRAGOR = (
    ("Bor du i området", (
        "Vad planeras i [din ort] just nu, och när kan jag tycka till?",
        "Vad har beslutats om [skolan, vägen eller platsen] de senaste åren?",
        "Vilka detaljplaner pågår nära [din ort], och vilket steg är de i?",
    )),
    ("Förtroendevald", (
        "Vad står på kommunstyrelsens nästa möte som rör [din förening eller ort], "
        "och vad har beslutats tidigare i samma frågor?",
        "Vilka ärenden i [nämnden] går att påverka inom partiet innan nämnden beslutar?",
        "Sammanfatta vad kommunens protokoll säger om [ämnet] sedan 2022, med paragraf och datum.",
    )),
)

SLUT = " Svara på enkel svenska och länka källan till varje uppgift."


def fraga_ai(sajt: Sajt) -> str:
    llms = f"{webbplatsen(sajt.repo)}llms.txt"
    innehall = (
        f"<p>Ge AI-chatten den här länken:</p>{kopierbar(llms)}"
        f"<h2>Så gör du</h2>{SA_GOR_DU}"
        + "".join(grupp(rubrik, fragor, llms) for rubrik, fragor in FRAGOR)
        + '<script src="kopiera.js" defer></script>'
    )
    return sida(sajt, SIDA, "Fråga en AI", innehall)


def grupp(rubrik: str, fragor: tuple[str, ...], llms: str) -> str:
    return f"<h2>{rubrik}</h2>" + "".join(kopierbar(f"Läs {llms}. {fraga}{SLUT}") for fraga in fragor)


def kopierbar(text: str) -> str:
    return (
        f'<div class="kopierbar"><p>{escape(text)}</p>'
        '<button type="button" data-kopiera hidden>Kopiera</button></div>'
    )
