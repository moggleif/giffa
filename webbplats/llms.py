"""Krav: K41 i KRAV.md, beslut 0023. Test: tests/test_llms.py.

`llms.txt` i sajtens rot, enligt https://llmstxt.org/: ingången för en
AI-chatt som fått en länk till Giffå. Den pekar på ärendena som data och
på projektets andra sajter, som var och en har sin egen `llms.txt`.
"""

from webbplats.mall import Sajt, webbplatsen

SYSTRARNA = (
    ("kungsbackakommun", "Kungsbacka kommun",
     "kommunens kallelser, handlingar och protokoll som Markdown, med index över dokument och paragrafer"),
    ("regionhalland", "Region Halland", "regionens handlingar och protokoll i samma format"),
    ("politik", "Kungsbacka i siffror", "statistik om befolkning, skola och val, med siffrorna som JSON"),
)

INLEDNING = """# Giffå

> Vad som föreslås, beslutas och byggs i Kungsbacka kommun, ort för ort:
> kommunstyrelsen, nämnderna, bygglov, detaljplaner och Region Halland.
> Varje ärende visar stegen och när man kan tycka till, med källan länkad.

Sidorna är sammanställda med AI ur offentliga uppgifter. Ange källan till
varje uppgift och be läsaren kontrollera mot den. Giffå återger och drar
inga slutsatser.

Varje ärende har en eller flera orter, och varje ort hör till en förening.
Indelningen står i [OMRADE.md]({repo}/blob/main/OMRADE.md).

## Ärendena

- [Alla ärenden som JSON]({sajten}arenden.json): status, orter, föreningar, händelser, tillfällen att tycka till och källor
- [Formatet för ett ärende]({repo}/blob/main/bevakning/README.md): vad stegen och fälten betyder
- [Ärendena som Markdown]({repo}/tree/main/bevakning): en fil per ärende
- [Tycka till nu]({sajten}index.html#tycka-till)
- [Kommunstyrelsens nästa möte, punkt för punkt]({sajten}ks-motet.html)
- [Varifrån uppgifterna kommer]({sajten}bevakar.html)
"""

KLONA = """
## Söka i en egen kopia

En AI med terminal söker snabbast i en klon. Repona är publika; ta bara
senaste versionen, eftersom historiken är stor:

    git clone --depth 1 https://github.com/{agare}/giffa
    git clone --depth 1 https://github.com/{agare}/kungsbackakommun

Sök sedan med `grep -ril` efter en ort, ett diarienummer eller en
fastighet. Ärendena ligger i `bevakning/`, handlingarna och protokollen i
`data/<kommun>/<organ>/<år>/<datum>/`, och kommunens ärenden steg för steg i
CSV-filer som `initiativ/<kommun>.csv` och `detaljplaner/<kommun>.csv`,
som kungsbackakommuns AGENTS.md räknar upp.
"""


def llms(sajt: Sajt) -> str:
    agare = sajt.repo.rsplit("/", 2)[-2]
    systrar = "".join(syster(agare, *rad) for rad in SYSTRARNA)
    inledning = INLEDNING.format(repo=sajt.repo, sajten=webbplatsen(sajt.repo))
    return inledning + "\n## Projektets andra sajter\n\n" + systrar + KLONA.format(agare=agare)


def syster(agare: str, namn: str, rubrik: str, om: str) -> str:
    repo = f"https://github.com/{agare}/{namn}"
    return f"- [{rubrik}]({webbplatsen(repo)}llms.txt): {om}. Repo: {repo}\n"
