---
name: runda-2-sortera-och-skriva
description: Fas R2 i Giffå. Använd efter insamlingen för att föra varje träff till ett befintligt eller nytt ärende i bevakning/.
---

# Fas R2 – Sortera och skriv

Skapa en gren innan något skrivs.

1. **Sortera.** Hör träffen till ett ärende som redan finns i `bevakning/`
   (samma diarienummer, plan eller fastighet)? Då är den en ny händelse
   där. Annars blir den ett nytt ärende.
2. **Skriv** enligt formatet i `bevakning/README.md`. Ett nytt ärende blir
   en fil i källans mapp – regionens egna ärenden i `bevakning/region/`,
   regionens yttrande över en detaljplan i planens ärende – och en ny
   händelse läggs överst, med datum och länk,
   och `status` uppdateras när händelsen ändrar den. Länka handlingarna
   som steget bygger på efter `Handlingar: `, och skriv *Förslaget i
   korthet* när ett planförslag eller program kommer ut (K25).
3. **Tycka till.** Gå igenom *Kommande sammanträden* i månadens issues och
   kallelserna som har kommit, kommunens och regionens. Ska ett bevakat ärende upp, eller pågår ett
   samråd eller en granskning, skriv det under *Tycka till* i ärendet med
   datum och källa. Har ett arbetsutskott föreslagit ett beslut som inte
   står i någon kallelse än, skriv det som `vantas` med organets nästa
   sammanträde ur kommunhandlingars kalender. Se också efter nästa steg för
   ärendena i kommunhandlingars tabeller för lokalbehov, initiativ och
   handlingsplaner. Tillfällen som har ägt rum flyttas till *Händelser*
   (`bevakning/README.md`).
4. **Tidningarna.** För in varje artikel som hör till ett ärende under
   *I media och debatt*, i datumordning nyast först. En artikel som
   handlar om flera ärenden står under vart och ett; en som bara nämner
   orten i förbigående tas inte med. Stäng veckans issue med etiketten
   `tidningar` när det är genomgånget.
5. **Siffrorna.** Har en nämnds årsredovisning kommit, för in årets värde
   i *Siffror* för de ärenden som har avsnittet (K43). Halvårsvärden ur
   delårsrapporten blir en händelse, inte ett värde i diagrammet.
6. **Rundan.** Lägg rundans period sist i `bevakning/rundor.csv`; det är
   den som visas som *Nytt* på startsidan. Bygg sidan och kör testerna
   enligt `README.md` – ett ärende utanför formatet stoppar bygget.
7. Återge vad källan säger. Inga slutsatser, inga värderingar. Okänt skrivs
   som okänt.
8. Läs din egen diff mot reglerna i `AGENTS.md` innan fasen är klar.

Committa, och starta sedan granskningsagenten (`.claude/agents/granskare.md`)
med grenens namn och perioden. Hittar den något blockerande: rätta och gör
om fasen.
