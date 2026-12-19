# Glimt för familjen

Använd Render Blueprint med render.yaml. START_DATE är första testdagen i formatet YYYY-MM-DD (UTC). INVITES innehåller sju unika slumpkoder separerade med komma. Skapa dem privat med exempelvis

    node -e "console.log(Array.from({length:7},()=>require('crypto').randomBytes(12).toString('hex')).join(','))"

Behåll ordningen på koderna under testet. Dela en kod privat per person. Koder går att återanvända på flera enheter. Bokmärken och ämnen sparas lokalt per kodplats i webbläsaren. Utloggning finns i ämnesmenyn. Ingen central statistik. Servern stänger åtkomsten efter 30 dygn. Redan laddade sidor kan fortfarande läsas. Stoppa tjänsten i Render när testet är klart.

Starta lokalt med node server.mjs och samma miljövariabler. Använd Node 22 eller senare. Testa med python check.py med Playwright och Chromium installerade på Linux. Bilder från Unsplash. Innehållet är testmaterial och behöver källgranskas inför bred lansering.

## Kortbiblioteket

cards.json innehåller 500 aktiva kort. Index används i delningslänkar och bokmärken. Bevara ordningen och lägg till nya kort sist. Null markerar borttagna matkort. Populärkulturkorten 48–57 avser Sverigetopplistan vecka 51 år 2026 och 58–67 Oscarsgalan 2026. Listorna är redaktionella ögonblicksbilder. De uppdateras manuellt.

- https://sverigetopplistan.se/chart/41?dspy=2026&dspp=51
- https://www.oscars.org/oscars/ceremonies/2026
- Historisk illustration av Helsingborg från 1589, Georg Braun, public domain via https://commons.wikimedia.org/wiki/File:Helsingborg_1589_Georg_Braun.jpg
- Övriga ämnesbilder från Unsplash.

## Familjefunktioner

Kortets fjärde fält är en fördjupning. Dagens quiz använder fem visade kort, förnyas vid nästa öppning en ny dag enligt svensk tid och sparar svar i webbläsaren. Min feedback i ämnesmenyn låter deltagaren dela sina markeringar via enhetens delningsmeny eller kopiera texten. Inga omdömen skickas automatiskt. Lokal lagring skiljer kodplatser åt men den som har tillgång till webbläsarens lagring kan läsa uppgifterna. Kör även python features.py för interaktionstester.

Kortens femte fält innehåller ett kort svar för quizalternativen. Det tredje fältet är hela svaret (fyra eller fem meningar) och visas också efter varje quizfråga.
