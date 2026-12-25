# Glimt för familjen

Använd Render Blueprint med render.yaml. START_DATE är första testdagen i formatet YYYY-MM-DD (UTC). INVITES innehåller sju unika slumpkoder separerade med komma. Skapa dem privat med exempelvis

    node -e "console.log(Array.from({length:7},()=>require('crypto').randomBytes(12).toString('hex')).join(','))"

Behåll ordningen på koderna under testet. Dela en kod privat per person. Koder går att återanvända på flera enheter. Bokmärken och ämnen sparas lokalt per kodplats i webbläsaren. Utloggning finns i ämnesmenyn. Ingen central statistik. Servern stänger åtkomsten efter 30 dygn. Redan laddade sidor kan fortfarande läsas. Stoppa tjänsten i Render när testet är klart.

Starta lokalt med node server.mjs och samma miljövariabler. Använd Node 22 eller senare. Testa med python check.py med Playwright och Chromium installerade på Linux. Bilder från Unsplash. Innehållet är testmaterial och behöver källgranskas inför bred lansering.

## Kortbiblioteket

cards.json innehåller 500 kort, varav 420 visas i 21 ämnen. Servern filtrerar bort inaktiva ämnen. Bevara index för bokmärken och delade länkar.

- Historisk illustration av Helsingborg från 1589, Georg Braun, public domain via https://commons.wikimedia.org/wiki/File:Helsingborg_1589_Georg_Braun.jpg
- Övriga ämnesbilder från Unsplash.

Veta mer söker på kortets fråga med DuckDuckGo som standard i samma flik. Tillbaka återställer kortet och flödet. Under Ämnen → Sökmotor kan läsaren välja DuckDuckGo, Google, Bing eller Startpage. Valet sparas per profil i webbläsaren.
