# Krav

Vad bevakningen ska göra, som Given/When/Then. Hur kraven skrivs står i
`.claude/skills/fas-1-3-krav-och-design/SKILL.md`.

## K1 – Ett ärende per fil

**Givet** att något i en ort i `OMRADE.md` har tagits upp i en källa i
`KALLOR.md`,
**när** en bevakningsrunda för in det,
**så** finns det som en fil i `bevakning/<källa>/` enligt formatet i
`bevakning/README.md`, med en länk till källan för varje händelse.

## K2 – Händelser läggs till, inte nya filer

**Givet** att ett ärende redan finns i `bevakning/`,
**när** samma ärende syns igen i en källa,
**så** läggs en ny händelse överst i den befintliga filen, och `status`
uppdateras när händelsen ändrar den.

## K3 – Sidan publiceras från main

**Givet** en ändring som sammanfogats till `main`,
**när** arbetsflödet `pages.yml` har kört,
**så** visar GitHub Pages sidan byggd ur den ändringen. Sidan byggs också
om varje morgon, så att passerade tillfällen att tycka till försvinner
(K12).

## K4 – Ärendena som tabell och kort

**Givet** ärenden i `bevakning/`,
**när** sidan byggs,
**så** står de i en tabell med en rad per ärende och en kolumn per år, där
varje händelse är en ikon som länkar till källan och där stegen skiljs åt
med form, inte bara färg. Under tabellen har varje ärende ett kort med ort,
organ, diarienummer, senaste steget och en länk *Läs mer* till ärendets
egen sida (K18). Raden i tabellen länkar också dit. Knappar ovanför väljer
förening och ort enligt K22; utan skriptet står alla.

## K5 – Kort startsida, listor på egna sidor

**Givet** ärenden med `status` `pågår` eller `beslutat`,
**när** sidan byggs,
**så** står de på sidorna *Pågår* respektive *Beslutat* i menyn, med
tidslinjen och korten. Startsidan visar bara *Tycka till nu* (K12), det
nya (K6) och hur många ärenden som står på *Pågår*, *Beslutat* och
*Historik*, med länkar.

## K6 – Nytt sedan förra rundan

**Givet** att den sista raden i `bevakning/rundor.csv` anger förra rundans
period,
**när** sidan byggs,
**så** visar startsidan överst perioden, radens anteckning och ett kort
för varje ärende med en händelse i perioden. Kortet visar de nya händelserna med källor bakom en hopfälld
del och länkar till ärendets sida (K18). Har inget ärende en ny händelse står
det, med perioden.

## K7 – Historik

**Givet** ärenden med `status` `klart` eller `avbrutet`,
**när** sidan byggs,
**så** står de på historiksidan och inte på *Pågår* eller *Beslutat*.

## K8 – Vad som bevakas

**Givet** `OMRADE.md`, `platser.csv` och `KALLOR.md`,
**när** sidan byggs,
**så** visar sidan *Vad vi bevakar* föreningarna med sina orter, platserna
och källorna ur just de filerna, och länkar till dem för reglerna.

## K9 – Länkar mellan sidan och repot

**Givet** en sida på webbplatsen,
**när** den visas,
**så** länkar sidfoten till repot och varje ärendes egen sida till ärendets fil, och
`README.md` länkar till webbplatsen.

## K10 – Hellre stanna än visa fel

**Givet** ett ärende som inte följer formatet i `bevakning/README.md` –
okänd status, ort, steg, nyckel eller okänt avsnitt, ett datum som inte går att läsa,
en källa utan `https`-länk, händelser som inte står nyast först eller samma
filnamn i två kataloger –
**när** sidan byggs,
**så** avbryts bygget med filens namn och felet, och inget publiceras.

## K11 – Månadens skanning

**Givet** orterna i `OMRADE.md`, platserna i `platser.csv`, diarienumren i
de ärenden som inte är klara eller avbrutna och förra rundan i
`bevakning/rundor.csv`,
**när** arbetsflödet `skanning.yml` körs den första i månaden eller för
hand,
**så** öppnas ett issue med etiketten `runda` som för varje dokument i
kommunhandlingar med sammanträdesdatum från början av förra rundans period
– eftersom protokoll publiceras veckor efter sammanträdet – listar datum,
organ, de sidor som nämner en term, en länk till den första och termerna.
Protokoll och kallelser står först och handlingarna hopfällda sist i
varje avsnitt.
Kommande sammanträden står för sig, ingen text ur handlingarna återges,
dokument utan text listas som inte sökta och källorna i `KALLOR.md` som
inte söktes automatiskt skrivs ut. Ett mellanslag i en term matchar också
radbrott, och ett diarienummer räknas också med mellanslag efter
prefixet. Blir rapporten för lång för ett issue kortas den, och hela finns
som artefakt. Finns dagens issue redan öppnas inget nytt.

## K12 – Tycka till i rätt tid

**Givet** ärenden med avsnittet *Tycka till*, där varje rad är ett
kommande samråd, en granskning, ett yttrande, ett beslut eller ett väntat
beslut med datum och källa,
**när** sidan byggs,
**så** listar startsidan under *Tycka till nu*, före det nya, alla
tillfällen från och med byggdagen med det närmaste först och en länk till
ärendet. Ärendets kort och rad i tabellen markerar dess kommande
tillfällen, en kort förklaring säger vad man kan göra i varje steg, med
källa, ett väntat beslut märks preliminärt och det som har passerat visas
inte. Ett annat steg i avsnittet
stoppar bygget.

## K13 – Veckans kallelser

**Givet** kommunhandlingars kallelser och handlingar till sammanträden
efter dagen, och samma termer som i K11,
**när** arbetsflödet `kallelser.yml` körs på måndagen eller för hand,
**så** öppnas ett issue med etiketten `kallelser` som listar datum, organ,
sidor och termer per dokument som i månadens skanning, med handlingarna
hopfällda och dokument utan text listade som inte sökta. Hela rapporten
sparas som artefakt. Finns inga
träffar öppnas inget issue, och finns veckans issue redan öppnas inget
nytt.

## K14 – Läsbar för alla

**Givet** en sida på webbplatsen,
**när** den visas,
**så** är brödtexten minst 18 punkter och ingen text mindre än 15, den
första länken hoppar förbi menyn till innehållet, allt som går att välja
får en tydlig fokusram, knappar och stegikoner har träffytor på minst 32
punkter och löptexten står i en spalt på högst cirka 70 tecken.

## K15 – Datum som man säger dem

**Givet** ett datum på sidan,
**när** sidan byggs,
**så** står det som man säger det, till exempel *24 november 2026*, med
ISO-datumet i `datetime`. Ett tillfälle att tycka till visar också
veckodagen och hur många dagar det är kvar räknat från byggdagen i svensk
tid, till exempel *tisdag 24 november 2026, om 14 dagar*. Sidfoten säger
när sidan byggdes på samma sätt.

## K16 – Stegen i klarspråk

**Givet** stegen i `bevakning/README.md`,
**när** sidan byggs,
**så** har varje steg ett kort namn och betydelsen ur tabellen där, som
står i teckenförklaringen överst på varje lista. Ikonens text
börjar med stegets namn och datum, kortet säger *Senaste steget:* med
namn och datum, och årtalen på kortet står som *Pågått 2014–2026*.

## K17 – Så gör du

**Givet** ett kommande tillfälle att tycka till enligt K12,
**när** sidan byggs,
**så** har varje tillfälle på ärendets kort och sida en rad *Så gör du:*
för just det steget med en länk till källan. Under *Tycka till nu* (K31)
står förklaringen *Så kan du påverka, steg för steg* en gång, direkt
under rubriken och hopfälld, i stället för vid varje tillfälle.

## K18 – En egen sida per ärende

**Givet** ett ärende i `bevakning/`,
**när** sidan byggs,
**så** har det en egen sida `arende/<filnamn>.html` med ort, organ,
diarienummer, status, ingress, tillfällena att tycka till, alla händelser
med källor och handlingar (K25), länkarna under *I media och debatt*
– varje post med en tidningsikon och källans namn först, så att den
syns som press och inte som en handling – och en länk till filen i repot. Kort, tabellrader, *Tycka till nu* och
*Nytt sedan förra rundan* länkar dit, och adressen är densamma vilken status ärendet än har.

## K19 – Det som rör sig först

**Givet** ärenden med `status` `pågår`,
**när** sidan *Pågår* byggs,
**så** står, efter de uppmärksammade (K29), först de som har en händelse de senaste två åren (730 dagar)
räknat från byggdagen, och sedan, under en egen rubrik med datumet, de som
inte har det, med en mening om att det som inte syns i källorna inte
betyder att inget har hänt. Kortet visar när det senaste steget togs (K16).
Ärendefilernas status ändras inte.

## K20 – Korten på mobilen

**Givet** en lista med ärenden,
**när** den visas på en skärm högst 640 punkter bred (40 rem à 16
punkter i mediefrågan),
**så** visas korten och teckenförklaringen men inte tidslinjen; korten har
samma ärenden och länkar till ärendenas sidor. På en bredare skärm visas
tidslinjen också.

## K21 – Valet följer med

**Givet** att en förening eller en ort har valts med knapparna på en lista
eller startsidan,
**när** sidan visas med skriptet,
**så** står valet i adressen (`?forening=Förening Åsa`, `?ort=Åsa` eller
båda),
bakåtknappen återställer förra valet och en länk med valet visar samma
urval. Sidans länkar till andra sidor på webbplatsen tar med valet, också
från sidor utan knappar,
så att valet följer med tills läsaren väljer om. Utan skriptet står allt.

## K22 – Fyra föreningar, allt utan val

**Givet** föreningarna och deras orter i `OMRADE.md`, där varje ort står
under en enda förening,
**när** en lista eller startsidan visas,
**så** syns alla ärenden tills läsaren väljer. Knapparna visar *Alla* och
föreningarna i filens ordning, och under dem alla orter i en rad i
bokstavsordning, så att en ort går att välja direkt. En vald förening visar
ärendena i dess orter och bara dess ortknappar; en vald ort visar bara den
ortens ärenden, och väljs en förening efteråt står orten kvar om den hör
dit. En tryckt knapp som trycks igen släpper sitt val, *Alla* släpper
båda. Blir en lista tom för valet står det så. En ort under två
föreningar, eller en förening utan orter, stoppar bygget.

## K23 – Fastigheten på kartan

**Givet** en fastighetsbeteckning som *Ölmanäs 1:17* eller
*Frillesås-Rya 3:77* i ett ärendes ingress, händelser eller tillfällen
att tycka till,
**när** sidan byggs,
**så** är beteckningen en länk till Kungsbackas karta som visar just den
fastigheten. Kartan hämtas inte; bara länken byggs. Ett ord med versal
närmast framför hör till trakten, som i *Ölmevalla Hallen 1:17* och
*Nedre Ögärdet 2:13*, utom när det inleder meningen (*På Särö 1:493*).
Ett bolagsnamn som *Castellum Varla 3:34 AB* länkas inte. I en uppräkning eller
ett intervall som *Åsa 5:153 och 5:89* eller *Bäcken 1:31–1:34* får varje
nummer en egen länk med trakten från den första beteckningen.

## K24 – Platser, gator och detaljplaner på kartan

**Givet** en plats ur `platser.csv`, ett gatunamn eller ett plannummer
efter ordet *detaljplan* eller *plan* i ett ärendes ingress, händelser
eller tillfällen att tycka till,
**när** sidan byggs,
**så** är namnet en länk till kartans sökning på det, som för
fastigheterna i K23. En gata länkas utan husnummer. Platser av typen
förening, hemtjänst, detaljplan, planprogram, planbesked, område och
vatten länkas inte, eftersom de inte är en plats som säkert går att söka
fram. Ett förled som *Gamla* i *Gamla Särövägen* hör till gatan. Länkarna
till kartan öppnas i en ny flik, också i rubrikerna.

## K25 – Handlingarna intill steget

**Givet** ett steg i ett ärende vars underlag finns bland handlingarna,
som tjänsteskrivelse, planbeskrivning, karta eller utredning,
**när** ärendets sida byggs,
**så** står länkar direkt till handlingarna under steget, på ärendets
sida som under *Tycka till nu* och *Nytt sedan förra rundan*, så att man inte
behöver leta i protokollet eller kallelsen. En länk går till sidan i
kommunhandlingars text, eller till kommunens PDF på rätt sida när handlingen
är en karta eller bild som inte blir text. Har ärendet ett förslag med
innehåll, som ett planprogram eller en planbeskrivning, står *Förslaget i
korthet* överst: några punkter om vad förslaget innebär, var och en med en
länk till sidan den bygger på.

## K26 – Handlingarna intill protokollet varje söndag

**Givet** händelser i `bevakning/` som bara länkar ett protokoll, och
kommunhandlingars handlingar och kallelser till samma sammanträde,
**när** arbetsflödet `handlingar.yml` körs på söndagen eller för hand,
**så** läggs ärendets handling intill protokollet och arbetsflödet öppnar
en PR. En sida hör till ärendet när paragrafens diarienummer står i sidans
huvud, eller, när huvudet saknar diarienummer, ärendets hela rubrik.
Tjänsteskrivelsen – en sida med rubriken TJÄNSTESKRIVELSE överst – länkas
som *Tjänsteskrivelse*; finns ingen länkas ärendets första sida som
*Handlingarna i ärendet*. Gick handlingarna inte att hämta länkas
sammanträdets PDF med punkten i kallelsen. Protokollet står kvar. En
händelse som redan har handlingar, eller vars datum inte är sammanträdets,
lämnas som den är. Förteckningar och förslagslistor över många ärenden
länkas inte, och ett allmänt ärende som information eller anmälan av beslut
länkas bara till en tjänsteskrivelse. Hittas inget ändras inget och ingen PR
öppnas.

## K27 – Uppmärksammat, med namnen folk använder

**Givet** att projektägaren skrivit ett namn – det ärendet kallas i
folkmun, eller ett gemensamt ämne som *Dagvatten och översvämningar* – och
ett eller flera ärenden i `bevakning/uppmarksammade.csv`, med en källa till
namnet,
**när** sidan byggs,
**så** står namnen under *Ärenden med mer uppmärksamhet* på startsidan, i den ordning de
står i filen, med sina ärenden under och deras artiklar ur *I media och
debatt* med tidningsikon. Källan till namnet står i filen, inte på
sidan; en tidningsartikel som gav namnet står under ärendet i *I media
och debatt*. Namnet
står också under rubriken som en färgad etikett: på ärendets kort och egna
sida efter orden *Uppmärksammat som*, och i tidslinjen med samma ord bara
för skärmläsare, så att den som känner ärendet under ett annat
namn känner igen det. Ortsvalet gäller rutan som allt annat, för namnen
och för varje ärende under dem. Ett ärende som inte finns, ett tomt fält,
samma namn och ärende två gånger eller en källa som är en länk men inte en
https-länk stoppar bygget.

## K28 – Sök på alla projektets sajter från sajtraden

**Givet** en sida på någon av projektets sajter (K35) med skript,
**när** man trycker på knappen *Sök* i sajtraden och skriver minst två
tecken i fältet som fälls ut under raden,
**så** syns medan man skriver träffarna i varje sajts sökindex
(`sok.json` bredvid sajtens start), sajt för sajt med den visade sajten
först, och i varje sajt grupp för grupp. En träff är en post där varje
ord finns, utan hänsyn till stora och små bokstäver; poster där alla ord
finns i det som söks först står först, och de andra märks *nämns i
texten*. Varje sajt och grupp har en rubrik, gruppen med antalet; orden är
markerade i rubrikerna, och högst tjugo träffar per grupp står direkt,
resten bakom en knapp *Visa alla*, som lämnar fokus på den första av de
nya. En sajt vars index inte gick att hämta, eller inte har formatet, sägs
med en rad. Finns ingen träff står det. Escape eller ett nytt
tryck på knappen fäller ihop fältet. På en sida som ber om det är fältet
utfällt från början, och indexen hämtas när man börjar skriva. Ingenting skickas till någon annan värd.

På Giffå söks ärendena i rubriken, orterna, organet, diarienumret och
namnen ur `bevakning/uppmarksammade.csv` först, och i texten – ingressen,
förslaget i korthet, händelserna och tillfällena att tycka till – sedan;
ett namn som orden finns i står under ärendet. Valet av förening och ort
(K22) gäller ärendena, och gruppens rubrik säger då vilket val. Punkterna
på sidan *KS-mötet* (K34) söks i rubriken och diarienumret först, och i
förslaget och sammanfattningen sedan. Sidan *Sök* listar alla ärenden,
så att den också går att använda utan skript, och har fältet utfällt.

## K29 – Uppmärksammat först i listorna

**Givet** ärenden i `bevakning/uppmarksammade.csv` (K27),
**när** listorna *Pågår*, *Beslutat* och *Historik* byggs,
**så** står de uppmärksammade ärenden som hör till listan först, under
rubriken *Ärenden med mer uppmärksamhet* och i namnens ordning i filen – först namnet
som står överst, med dess ärenden i radernas ordning – och
resten följer under som förut: på *Pågår* med uppdelningen i det som rört
sig och det som stått still (K19), på de andra under *Övriga ärenden*.
Namnen står som färgade etiketter i tidslinjen och på korten. Har listan
inget uppmärksammat ärende ser den ut som förut.

## K30 – Två spår, ett tecken och en färg var

**Givet** ett steg eller ett tillfälle att tycka till,
**när** sidan byggs,
**så** hör det till ett av två spår: *tycka till för alla* (samråd och
granskning) eller *diskutera i partiet* (allt annat: information, förslag,
yttrande och beslut, där partierna kan ta upp ärendet före
sammanträdet). Varje spår har ett eget tecken – en pratbubbla för alla,
två personer för partierna – och en egen färg, och samma tecken och färg
står vid varje tillfälle och steg: i tidslinjens markering, på korten,
under *Tycka till nu* och under *På väg upp*. Tidslinjens
ikoner för samråd och granskning har allas färg och för förslag, yttrande
och information partiernas; beslut, byggs och klart är gröna och
avbrutet rött, eftersom de säger hur det gick. Tecknet har spårets namn som text för
skärmläsare. Etiketterna för uppmärksammade ärenden har en tredje färg.

## K31 – Tycka till nu som en kalender

**Givet** de kommande tillfällena att tycka till (K12),
**när** startsidan byggs,
**så** står de under *Tycka till nu* dag för dag, med dagen som rubrik med
veckodag och hur många dagar det är kvar, och under varje dag en rad per
ärende med spårets tecken (K30), ärendet, orten, vad som ska hända,
källan och handlingarna (K25). Inledningen förklarar de två tecknen. En
dag utan ärenden för det valda urvalet döljs.

## K32 – På väg upp

**Givet** pågående ärenden vars senaste händelse är en *information* och
som inte har något kommande tillfälle att tycka till,
**när** startsidan byggs,
**så** står de ärenden vars information är högst ett år gammal räknat från
byggdagen under *På väg upp*, sist på startsidan, med det nyaste
först: partiernas tecken (K30), ärendet, orten, datumet och källan. Listan
säger bara att ett organ har informerats och inget om när ett beslut
kommer. Finns inget står det.

## K33 – Processtegen för planerna

**Givet** en pågående plan – en detaljplan, också en ändring eller ett
upphävande av en, eller ett planprogram, efter hur rubriken börjar –
**när** dess kort och egna sida byggs,
**så** visar *Var planen står* stegen i ordning – för en detaljplan
*Uppdrag, Samråd, Granskning, Antagande*, för ett planprogram *Uppdrag,
Samråd, Godkännande* – och för varje steg om det är klart, är där planen
står nu, är nästa steg eller kommer senare. Läget syns i färg, tecken och
ord tillsammans: klart och passerat grönt med ✓, steget nu fyllt i
accentfärgen med ●, nästa steg med streckad accentkant och →, senare steg
neutrala med ○, i ljust och mörkt tema. Bara det händelserna säger
räknas: ett samråd och en granskning på sitt steg, ett uppdrag på ett
förslag eller beslut som säger *uppdrag att upprätta* (eller *bad …
upprätta*) eller *godkände projektbeställning*, ett antagande på ett
beslut som säger att planen antogs (*antog detaljplanen*, *antog
ändringen av detaljplan …*, *antog det reviderade planförslaget*), inte
ett avtal eller yttrande och inte *inte antagit*, ett godkännande på ett beslut
som säger *godkände planprogrammet*. Ett kommande tillfälle med steget
beslut eller väntat beslut räknas till antagandet när det säger *anta*,
*antar* eller *antas* följt av *planen* eller *detaljplanen* och inte är
ett förslag om att föreslå (*föreslå att*), och till uppdraget när det
gäller *uppdraget att upprätta*. Steget nu är steget med den senaste
händelsen, så att en plan som börjat om står på sitt nya steg; nästa steg
är steget efter det. Också ett uppdrag eller en projektbeställning efter
ett samråd sätter därför planen tillbaka på uppdraget.

Ett klart steg och steget nu har datumet för den senaste händelsen i
steget (*klart, …*, *nu, …*). Ett steg före steget nu utan egen händelse
står som *passerat*, inte klart. Steget nu, nästa steg och ett senare
steg har datumet för sitt kommande tillfälle när det finns (*nästa, …*,
*kommer, …*); annars står nästa steg som *nästa, inget datum än* och ett
senare steg som *inget datum än*. Säger ingen händelse vilket steg planen
står på är rubriken *Var planen står: okänt* och stegen visas neutrala,
med de datum som finns för kommande tillfällen.

När planen nått sitt sista steg, antagandet eller godkännandet, är det
steget klart och rubriken *Var planen står: antagen* (eller *godkänd*),
med *laga kraft* och datum när en händelse från och med det steget säger
att planen fått eller vunnit laga kraft, och annars med *överklagad* när
en senare händelse nämner *överklagandet av antagandet*. Under stegen står då vad som
händer med ärendet efter planen: *Härnäst:* nästa kommande tillfälle i ärendet, vad det än gäller,
eller annars *Senast:* den senaste händelsen efter steget som inte gäller
laga kraften, med datum och källa.

Säger en information att antagandet eller planen upphävts räknas bara det
som hänt efter det första upphävandet, om något av det är ett steg;
annars visas planen fram till upphävandet. Upphävandet står med datum och
källa under stegen, och texten säger vilket av de två som visas. Under
stegen på ärendets sida länkar *Stegen i plan- och bygglagen* till lagen.
Avgjorda planer och andra ärenden har ingen stege.

## K34 – Kommunstyrelsens kommande sammanträde punkt för punkt

**Givet** kommunstyrelsens sammanträden i kommunhandlingars kalender,
**när** sidan byggs,
**så** visar sidan *KS-mötet* det första sammanträdet i kalendern från och
med byggdagen. Finns dess kallelse inte i kommunhandlingar än visas i
stället det senaste sammanträdet före byggdagen som har en kallelse, med
en varningsruta överst som säger att det är föregående sammanträde, inte
nästa, och datumet för nästa. Under rubriken står länkar till kallelsen,
handlingarna och datapoolens sida för sammanträdet och sedan dagordningen
i kallelsens ordning med varje punkt som ett kort. Alla punkter visas och
ingen sorteras bort. Sidan har inget val av förening eller ort, och ett
val på de andra sidorna följer inte med i länken dit.

Kortet har överst punktens nummer och märken: de orter i `OMRADE.md` som
rubriken eller förslaget nämner, själva eller genom en plats i
`platser.csv`, högst fyra sökord (högst två ord ur rubriken från en fast
lista, som *Planbesked* eller *Taxa*, och platserna som rubriken eller
förslaget nämner) och, efter *i handlingen*, de orter som bara handlingen
nämner. Sedan kommer rubriken och förslaget till beslut som de står i
kallelsen, med fastigheter och platser länkade till kartan (K23),
diarienumret, sammanfattningen ur tjänsteskrivelsen, en länk till
handlingens sidor och en, *Fullständig historik*, till punkten på
datapoolens sida med varje paragraf i alla organ med samma diarienummer.
Har ett ärende i `bevakning/` punktens diarienummer står det som *Följs i
Giffå* med länk och ärendets händelser. Har ärendet numret utan förled
märks kopplingen som osäker, eftersom nämnderna har egna serier med samma
siffror. Har ett ärende ett annat nummer med förled som står i handlingen
står det att handlingen nämner det.

Det som saknas sägs: en rubrik eller ett förslag som inte gick att läsa,
en punkt utan förslag, utan diarienummer, utan egen handling eller utan
sammanfattning, en dagordning som inte gick att läsa, en kallelse som inte
finns i datapoolen än när inget tidigare sammanträde har någon, ett nästa
sammanträde som inte finns i kalendern och att inget sammanträde finns.
Länken till handlingarna står bara när de finns i datapoolen.
Dagordningen, handlingens sidor och sammanfattningen tolkas med
kommunhandlingars kod (K54 där), inte med en egen.

## K35 – En gemensam meny för projektets sajter

**Givet** projektets sajter, Giffå, Kungsbacka kommun
([kungsbackakommun](https://github.com/moggleif/kungsbackakommun)),
Kungsbacka i siffror ([politik](https://github.com/moggleif/politik)) och
Region Halland ([regionhalland](https://github.com/moggleif/regionhalland)),
som alla laddar `sajter.css` och `sajter.js` från Giffå,
**när** en sida på någon av dem visas,
**så** står överst en sajtrad med de fyra sajterna där den visade är
markerad, och under den sajtens egen meny i samma form på alla sajter:
sajtens namn som länk till dess start och högst sex poster, där en post är
en länk eller en rubrik som fäller ut en undermeny, eventuellt med grupper.
Med skriptet står sajtens namn bara i sajtraden: menyn visar då bara
posterna, och ingen sidas rubrik (`h1`) är sajtens namn – startsidans
rubrik säger vad sajten visar.
En undermeny med grupper står under hela menyn och bryter grupperna till
en ny rad när de inte får plats bredvid varandra.
Bara en undermeny är öppen åt gången, och Escape eller ett klick utanför
stänger den. Undermenyn med den visade sidan är markerad, liksom sidan. På
en skärm högst 640 punkter bred är sajtraden en enda rad: den visade sajten,
knappen *Sök* (K28), knappen för mörkt tema (K36) och knappen *Meny*, som fäller ut menyn med de andra sajterna sist under
*Projektets andra sajter*. Utan skriptet står sajtens meny som en lista
med sajtens namn först och ingen sajtrad.

Giffås startsida har rubriken *Vad händer där du bor?*.

Giffås meny är *Tycka till*, *Pågår*, *Beslutat* (med *Beslutat* och
*Historik*), *KS-mötet*, *Sök* och *Om*. Valet av förening och ort (K22)
står bakom en knapp *Ort:* med det valda, eller *Alla*, som fäller ut
knapparna; knappen syns bara med skriptet.

## K36 – Mörkt tema på alla projektets sajter

**Givet** en sida på någon av projektets sajter (K35), som laddar
`tema.js` i sitt `<head>` och skriver sina färger med ett ljust och ett
mörkt värde, **när** sidan visas i en webbläsare som klarar
`light-dark()`, **så** har sajtraden en knapp med en ikon – en måne, och
en sol när temat är mörkt – som byter mellan ljust och mörkt tema och är
nedtryckt när temat är mörkt. Valet sparas och gäller på alla sajterna,
också vid nästa besök, från första ritningen; i en webbläsare som
spärrat lagringen gäller det bara på sidan. Utan val följer temat
läsarens inställning. På en skärm högst 640 punkter bred står knappen
på sajtradens enda rad efter knappen *Sök*, närmast *Meny*, och
raden blir aldrig bredare än skärmen: ett namn som inte får plats
kortas. På en bredare skärm står knappen längst till höger i sajtraden.
En webbläsare utan `light-dark()` visar ljust tema och ingen knapp. Alla
Giffås sidor har mörkt tema.

## K37 – Tidningarnas artiklar varje morgon

**Givet** tidningarnas RSS-flöden i `tidningar/floden.csv`,
**när** arbetsflödet `tidningar.yml` körs på morgonen eller för hand,
**så** förs artiklarna in i veckans issue med etiketten `tidningar`, en
per rad i ärendenas format för *I media och debatt* – datum, rubriken som
länk och tidningen – med de ord som träffade på en egen rad under. En
artikel tas med när rubriken eller ingressen nämner en ort ur
`OMRADE.md`, en plats ur `platser.csv` eller ett namn ur
`bevakning/uppmarksammade.csv` som hela ord, och något kommunen
beslutar om. En artikel som ett ärende eller
veckans eller förra veckans issue redan länkar tas inte med igen. Ett
flöde som inte gick att läsa eller tolka, eller som `robots.txt` spärrar,
står i issuet med orsaken, också när det inte finns några träffar; saknas
`robots.txt` är flödet tillåtet. Finns veckans issue fylls det på med en
kommentar; finns inga nya träffar och lästes alla flöden händer inget.

## K38 – En varning om AI överst på alla projektets sajter

**Givet** en sida på någon av projektets sajter (K35) som laddar
`sajter.js`, **när** sidan visas, **så** står överst, ovanför sajtraden,
en smal rad i dämpad färg med en varningstriangel och texten *Skapad med
AI ur offentliga uppgifter från kommunen, regionen och statliga
myndigheter. Fel kan förekomma, så kontrollera mot källan.* Raden går inte att stänga. Den följer temat (K36), och på en
skärm 320 punkter bred bryts texten så att sidan aldrig blir bredare än
skärmen. Triangeln läses inte upp; raden är märkt som en notering.

## K39 – Regionens handlingar i rundan och på sidan

**Givet** Region Hallands kallelser, protokoll och bilagor som text i
`moggleif/regionhalland`, med samma format som kommunens,
**när** månadens skanning (K11) eller veckans kallelser (K13) körs,
**så** söks regionens handlingar på samma sätt som kommunens, efter samma
termer och dessutom kommunens namn, *Kungsbacka* och *Kungsbackas*, som
hela ord. Varje källa får sitt eget issue, med källans namn i rubriken,
och bilagorna ligger hopfällda med handlingarna. Ett ärende som regionen
driver – vård, kollektivtrafik, vägar i den regionala planen,
folkhögskolan – ligger i `bevakning/region/` med regionens organ som
`organ`, och dess händelser och tillfällen att tycka till länkar
regionens protokoll och kallelser på regionens webbplats. När en region-
nämnd yttrar sig över ett ärende som kommunen driver, som en detaljplan,
står yttrandet som en händelse i det ärendet.

## K40 – Den byggda sidan har ett facit

**Givet** en fryst rot med ärenden som täcker sidans grenar
(`tests/fixtures/sajt/`), den frysta poolen för KS-mötet
(`tests/fixtures/pool/`) och en fryst byggtid,
**när** testerna körs, lokalt eller i Kontroll,
**så** byggs varje sida och `sok.json` ur dem och jämförs tecken för
tecken med filerna i `tests/facit/`; en sida som skiljer sig, saknas
eller tillkommit fäller testet. Är ändringen avsedd skrivs facit om med
`python3 -m tests.test_facit --skriv-om`, och diffen följer med i samma
ändring. Ärendena i `bevakning/` ingår inte, så en runda ändrar inte
facit; KS-mötet och sökindexet byggs dock med kungsbackakommuns kod, så
en ändring där fäller facit också här.

## K41 – En ingång för AI-chattar

**Givet** en AI-chatt som fått en länk till någon sida på Giffå,
**när** den läser sidan utan att köra skript,
**så** länkar sidfoten till `llms.txt` i sajtens rot. Den följer
[llmstxt.org](https://llmstxt.org/): en rubrik, en sammanfattning, en uppmaning
att ange källan till varje uppgift, länkar till `arenden.json`, till formatet
för ett ärende och ärendena i repot, och till projektets andra sajter (K35),
var och en med sin `llms.txt` och sitt repo, och sist hur repona klonas
utan historik och var i dem man söker. **Och** `arenden.json` har alla
ärenden med fälten ur front matter, orterna, föreningarna som orterna hör
till, namnen i folkmun, sidan, filen i repot, ingressen, förslaget i korthet,
siffrorna år för år (K43),
händelserna och tillfällena att tycka till med datum, steg, text, källa och
handlingar, och artiklarna i media.

## K42 – Sidan Fråga en AI

**Givet** sidan *Fråga en AI*, under *Om* i menyn,
**när** den visas,
**så** står först adressen till `llms.txt` att ge en AI-chatt, sedan tre
steg för att komma i gång, och sedan färdiga frågor i två grupper, *Bor du i
området* och *Förtroendevald*. Varje fråga börjar med att be AI:n läsa
`llms.txt` och slutar med att be om enkel svenska och källan till varje
uppgift; det som ska bytas ut står inom hakparentes. Med skript och urklipp
har varje text en knapp *Kopiera* som lägger den i urklipp och visar
*Kopierat* en stund; utan dem syns ingen knapp.

## K43 – Siffror år för år som diagram

**Givet** ett ärende som följs i siffror, som sjukfrånvaron eller
personalomsättningen i en nämnds årsredovisningar,
**när** ärendets sida byggs,
**så** står efter *Förslaget i korthet* ett linjediagram utan skript för
varje enhet, med enheten som rubrik när de är fler än en, ett mått per linje, åtskilda med färg, punktform och streckning, en skala
från noll och ett år på den vågräta axeln. Ett år utan värde bryter
linjen i stället för att ritas som noll. Under diagrammet går tabellen
*Siffrorna och källorna* att fälla ut, med varje värde, länken till sidan
det står på och en anmärkning när källan säger emot sig själv eller räknar
på ett nytt sätt. **Och** `arenden.json` har värdena (K41). Ett värde som
inte följer formatet, fler än tre mått i samma enhet eller två värden för
samma mått och år stoppar bygget.
