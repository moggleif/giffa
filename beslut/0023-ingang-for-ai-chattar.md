# 0023 – En ingång för AI-chattar: llms.txt, ärendena som data och sidan Fråga en AI

## Sammanhang

Projektägaren vill 2026-12-15 att en AI-chatt som får en länk till Giffå ska
hitta alla projektets repon och sajter, och att andra ska få hjälp att
börja använda AI på materialet. En AI-chatt läser oftast sidan utan att köra
skript, så den ser inte sajtraden (beslut 0013), varningen (beslut 0017)
eller sökningen (beslut 0018). Kungsbacka kommun och Region Halland har
redan en `llms.txt` med index över dokumenten; Giffå och Kungsbacka i
siffror saknade en. `robots.txt` och en sitemap läses bara i värdens rot,
`moggleif.github.io`, som inte är något av projektets repon.

## Beslut

- **`llms.txt` i Giffås rot** enligt [llmstxt.org](https://llmstxt.org/),
  byggd av `webbplats/llms.py`. Giffå är ingången: den länkar ärendena och
  varje annan sajts `llms.txt` och repo. Sajternas adresser räknas ut ur
  repots adress (`<ägare>.github.io/<repo>/`).
- **`arenden.json`** med alla ärenden som data, med stegens nycklar ur
  `bevakning/README.md`, så att en AI inte behöver läsa varje sida.
- **En länk i sidfoten**, *För AI-chattar: llms.txt*, på varje sida, så att
  den syns utan skript. De andra sajterna lägger samma länk i sin sidfot.
- **Sidan Fråga en AI** under *Om*: länken och färdiga frågor att kopiera,
  utan förklarande text utöver tre steg. Varje fråga ber om källan.
- **Det privata repot länkas inte.** Bara de publika sajterna står i
  `llms.txt`.

## Konsekvenser

- Listan över de andra sajterna står både i `docs/sajter.js` och i
  `webbplats/llms.py`. En ny sajt läggs till på båda ställena.
- `arenden.json` är knappt 1 MB med alla ärenden.
- *Om* i menyn blir en undermeny med *Vad vi bevakar* och *Fråga en AI*.
