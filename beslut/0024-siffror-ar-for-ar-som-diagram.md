# 0024 – Siffror år för år som diagram på ärendets sida

## Sammanhang

Projektägaren vill 2026-12-16 ha en sammanställning av arbetsmiljön i vård
och omsorg – sjukfrånvaro, personalomsättning och tystnadskultur – med allt
som går att hitta kopplat i en tidsserie. Nämndens årsredovisningar har
sjukfrånvaron från 2011 och personalomsättningen från 2016, men ett
ärende kunde bara bära händelser och punkter. Projektägaren vill hellre
visualisera än skriva långa texter.

## Beslut

- **Ett nytt valfritt avsnitt, *Siffror***, i ärendets fil: ett värde per
  rad med år, mått, värde, källa och en valfri anmärkning. Formatet står i
  `bevakning/README.md`, kravet i K43.
- **Linjediagram i SVG utan skript** (`webbplats/diagram.py`), så att
  sidan fungerar som förut utan skript och inget laddas utifrån. Måtten
  skiljs med färg, punktform och streckning, inte färg ensam, och färgerna
  är sajtens ljusa och mörka.
- **Ett år utan värde bryter linjen**, tomt är inte noll.
- **Källan till varje värde** står i en tabell under diagrammet som går att
  fälla ut, med en anmärkning där källan säger emot sig själv eller räknar
  på nytt sätt.
- **Ett diagram per enhet**, i stället för två axlar i samma diagram.
  Projektägaren ville också se heltid, frisknärvaro, medarbetare per
  enhetschef och antal anställda, som har andra enheter än sjukfrånvaron.
- **Högst tre mått per diagram**, så att varje linje har en egen färg,
  form och streckning.

## Konsekvenser

- Läsningen av en rad (`poster`, `lank`) flyttas till `webbplats/rad.py`,
  så att `arende.py` och `siffror.py` delar den.
- `arenden.json` får fältet `siffror`.
- Rundorna för in nästa års värde när årsredovisningen kommer.
