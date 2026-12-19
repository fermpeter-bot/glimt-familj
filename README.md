# Glimt för familjen

Använd Render Blueprint med render.yaml. START_DATE är första testdagen i formatet YYYY-MM-DD (UTC). INVITES innehåller sju unika slumpkoder separerade med komma. Skapa dem privat med exempelvis

    node -e "console.log(Array.from({length:7},()=>require('crypto').randomBytes(12).toString('hex')).join(','))"

Behåll ordningen på koderna under testet. Dela en kod privat per person. Koder går att återanvända på flera enheter. Bokmärken och ämnen sparas lokalt per kodplats i webbläsaren. Utloggning finns i ämnesmenyn. Ingen central statistik. Servern stänger åtkomsten efter 30 dygn. Redan laddade sidor kan fortfarande läsas. Stoppa tjänsten i Render när testet är klart.

Starta lokalt med node server.mjs och samma miljövariabler. Använd Node 22 eller senare. Testa med python check.py med Playwright och Chromium installerade på Linux. Bilder från Unsplash. Innehållet är testmaterial och behöver källgranskas inför bred lansering.
