# Giffå – bevakning av Kungsbacka, förening för förening

Vad som beslutas, planeras och byggs i Kungsbacka kommun, uppdelat på fyra
föreningars områden – Förening Åsa, Förening Kungsbacka, Förening Onsala
och Förening Särö (se [OMRADE.md](OMRADE.md)): kommunstyrelsen, dess
arbetsutskott, nämnderna, bygglov, detaljplaner och det kommunen publicerar
på kungsbacka.se.

**Sidan: <https://moggleif.github.io/giffa/>** – på startsidan när och var
man kan tycka till innan något beslutas, dag för dag och med två spår –
partierna före sammanträdet och alla i samråd och granskning – de
uppmärksammade ärendena med
namnen de har i folkmun, som också står först i varje lista, det nya
sedan förra rundan och sist det som är på väg upp, där ett organ har
informerats men inget förslag finns än; på
egna sidor det som pågår (det som rört sig de senaste två åren först), det
som är beslutat, en historik över det som är klart, kommunstyrelsens
kommande sammanträde punkt för punkt inför partiernas gruppmöte (det
föregående, märkt så, tills nästa kallelse finns), med
orterna varje punkt rör och ärendena i Giffå med samma
diarienummer, vad som bevakas och en sida för varje ärende. Listorna visar en tidslinje och kort, på mobilen bara
korten. Fastighetsbeteckningar, platser, gator och detaljplaner i ett ärende
länkar till kommunens karta. Varje pågående plan visar på kortet och sin sida var den står i plan- och
bygglagens process och vilka steg som kommer. Ärendets sida har länkar direkt till handlingarna
under de steg där underlaget finns och, för förslag med innehåll, förslaget i korthet.
Ett ärende som följs i siffror år för år, som sjukfrånvaron, visar dem som ett diagram med källan till varje värde.
Utan val syns allt; den som vill väljer en ort direkt, eller först en
förening för att bara se dess orter, bakom knappen *Ort:*, och valet står
i adressen och följer med mellan sidorna. Knappen *Sök* i sajtraden
söker medan man skriver på alla projektets sajter: här i allt på ärendena
och i punkterna på KS-mötet. Sidan *Sök* listar alla ärenden. Överst står en sajtrad till
projektets andra sajter, [Kungsbacka kommun](https://moggleif.github.io/kungsbackakommun/),
[Kungsbacka i siffror](https://moggleif.github.io/politik/) och
[Region Halland](https://moggleif.github.io/regionhalland/), som
laddar samma meny från Giffå: Giffå ritar den med `docs/sajter.js` och `docs/sajter.css`
([beslut 0013](beslut/0013-gemensam-meny-fran-giffa.md)). Sajtens namn står bara
i sajtraden, och ingen sidas rubrik upprepar det; på mobilen är sajtraden en
rad med sajten, knappen för mörkt tema och knappen *Meny*, och de andra sajterna står sist i menyn
([beslut 0014](beslut/0014-sajtens-namn-en-gang.md)). Knappen med månen i sajtraden
byter till mörkt tema på alla sajterna, och `docs/tema.js` sätter det valda temat innan
sidan ritas ([beslut 0015](beslut/0015-morkt-tema-i-sajtraden.md)). Ovanför sajtraden
står på alla sajterna en varning om att sidorna är skapade med AI och kan innehålla fel
([beslut 0017](beslut/0017-varning-om-ai-overst.md)). En AI-chatt som får en länk hittar
via sidfoten [`llms.txt`](https://moggleif.github.io/giffa/llms.txt), som pekar på alla ärenden
som data i `arenden.json` och på de andra sajternas `llms.txt`, och sidan *Fråga en AI* under
*Om* har frågor att kopiera ([beslut 0023](beslut/0023-ingang-for-ai-chattar.md)). Sidan byggs ur ärendena av `webbplats/` och publiceras
på GitHub Pages ([beslut 0002](beslut/0002-sidan-byggs-ur-arendena-i-pages-flodet.md)).
Sidan om kommunstyrelsens möte läses ur en utcheckning av
[kommunhandlingar](https://github.com/moggleif/kommunhandlingar) med dess
egen kod ([beslut 0012](beslut/0012-ks-motet-ur-datapoolens-kod.md)).
Bygg sidan lokalt, med kommunhandlingar utcheckat bredvid, med

```
pip install markdown-it-py==4.2.0
export PYTHONPATH=../kommunhandlingar/src
python3 -m webbplats _site https://github.com/moggleif/giffa ../kommunhandlingar
python3 -m unittest discover -s tests -t .
node --test tests/*.js
```

Testerna jämför också varje byggd sida med facit i `tests/facit/`, byggt
ur en fryst rot i `tests/fixtures/sajt/` ([beslut 0022](beslut/0022-facit-for-den-byggda-sidan.md)).
Är en ändring av sidan avsedd skrivs facit om med
`python3 -m tests.test_facit --skriv-om`, och diffen följer med.

## Struktur

```
bevakning/   Ett ärende per fil, ordnat efter källa, och rundorna (se bevakning/README.md).
.claude/     Agentinstruktioner: faserna och granskaren (se AGENTS.md).
beslut/      Beslut som är svåra att ändra.
KRAV.md      Vad bevakningen ska göra.
webbplats/   Bygger sidan ur bevakning/, OMRADE.md, platser.csv och KALLOR.md.
docs/        Sidans stil och skript, som kopieras med i bygget.
skanning/    Söker igenom kommunens och regionens handlingar inför rundan.
handlingslankar/ Lägger handlingarna intill protokollen i ärendena.
tidningar/   Läser tidningarnas flöden efter artiklar om orterna.
tests/       Testerna och facit för bygget, skanningen, handlingslänkarna och tidningarna.
KALLOR.md    Varifrån uppgifterna hämtas.
kunskap/     Bakgrund om orterna och om sidans läsare, med källor.
OMRADE.md    Föreningarna och vilka orter som hör till var och en.
platser.csv  Skolor, boenden, idrott, föreningar och planer i orterna.
```

Ett ärende att följa läggs upp som ett issue med mallen *Bevaka ett ärende*.

## Månadens runda

Den första i varje månad söker `skanning.yml` igenom kommunens och
regionens handlingar efter orterna, platserna och de öppna ärendena – i
regionens också efter kommunens namn – från början av förra rundans
period och öppnar ett issue per källa med etiketten `runda`
([beslut 0003](beslut/0003-manadens-skanning-i-actions.md),
[beslut 0020](beslut/0020-regionens-handlingar-i-rundan.md)).
Rundan – att föra in träffarna som ärenden – görs sedan av en agent enligt
faserna i `AGENTS.md`, till exempel genom att be den "köra rundan".
Sökningen går också att köra lokalt:

```
python3 -m skanning <kungsbackakommun>/data/kungsbacka https://moggleif.github.io/kungsbackakommun
python3 -m skanning --kommunnamn Kungsbacka --kommunnamn Kungsbackas \
  <regionhalland>/data/regionhalland https://moggleif.github.io/regionhalland
```

## Veckans kallelser

Varje måndag söker `kallelser.yml` igenom kommunens och regionens
kallelser och handlingar till kommande sammanträden på samma sätt och
öppnar ett issue per källa med etiketten `kallelser` när något träffar ([beslut 0005](beslut/0005-veckans-kallelser.md)).
Det som rör ett bevakat ärende förs in under *Tycka till*, så att det syns
på sidan före mötet. Lokalt: `python3 -m skanning --kommande …`.

## Tidningarna varje morgon

Varje morgon läser `tidningar.yml` Norra Hallands och SVT Hallands flöden
och för in artiklarna om orterna, platserna och de uppmärksammade ärendena
i veckans issue med etiketten `tidningar` (K37,
[beslut 0016](beslut/0016-tidningarnas-floden.md)). Söndagsrundan för in
dem under ärendenas *I media och debatt*. Lokalt: `python3 -m tidningar`.

## Söndagens handlingar och runda

Varje söndag lägger `handlingar.yml` ärendets handling ur samma
sammanträdes handlingar – tjänsteskrivelsen, ärendets sida eller
sammanträdets PDF – intill protokollet på de händelser som bara länkar
ett protokoll, och öppnar en PR (K26). Senare samma morgon gör en schemalagd
Claude-runda en bevakningsrunda ovanpå den: nya händelser, tillfällen att
tycka till och nya ärenden, i en PR som mergas automatiskt när granskningen
och kontrollerna är gröna ([beslut 0021](beslut/0021-sondagsrundan-mergas-automatiskt.md)). Rundan är
en schemalagd uppgift i Claude, inte en fil i repot
([beslut 0009](beslut/0009-handlingslankar-och-sondagsrunda.md)). Lokalt:
`python3 -m handlingslankar <kommunhandlingar>/data/kungsbacka https://moggleif.github.io/kungsbackakommun`.
