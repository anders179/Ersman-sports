# Arbetsfiler för Ersman Sports

Sidan finns på två ställen och ändringar ska ut på båda:

- Claude: https://claude.ai/artifact/ARfhqmTBRdN1z8TwyMLnQ4
- Webben: https://sport.ersman.se (roten i det här projektet, GitHub Pages)

## Filer

- `app/index.html`: startsidan, Mina lag och Vintersport. Ändra här.
- `src/tennis-t.html` och `src/tennis-s.js`: Tennis.
- `bygg.py`: slår ihop dem till `app2/index.html`, som är exakt sidan i Claude.
- `webb.py`: gör webbversionen av `app2/` och skriver den till `ersman-sports/`.
- `test/`: Playwright-tester som läser `app2/`.

## Så här gör man en ändring

1. Skapa en tom arbetsmapp. Klona projektet dit som `ersman-sports` och kopiera innehållet i `verktyg/` till arbetsmappen.
2. Skapa `app2/` och kopiera dit bilderna (jpg och svg) och de fyra json-filerna från projektets rot. Hämta de senaste json-filerna först, de uppdateras automatiskt varje dag.
3. Ändra i `app/` eller `src/`. Kör `python3 bygg.py` från arbetsmappen och testa.
4. Publicera `app2/index.html` i Claude (bara den filen, läget patch).
5. Kör `python3 webb.py`. Ångra json-filerna om bara utseendet ändrats: `git checkout -- data.json skidor.json tennis.json lottning.json`.
6. Kopiera ändrade arbetsfiler tillbaka till `verktyg/`, gör en commit och push till main.

Rör aldrig `CNAME`. Lägg aldrig in lösenord eller personuppgifter, projektet är publikt.

## Live

`live/worker.js` i projektets rot är servern för liveställningar, målskyttar och assist. Cloudflare lägger ut den vid varje push till main. Adressen står i `live-adress.txt`, och roten visar även status och antal anrop som är kvar. Testa med `node verktyg/test/live.mjs`. Spengler Cup saknas hos datatjänsten.

## Uppdateringar

Schemalagda uppgifter i Claude (svensk tid): Mina lag 07.41, Vintersport 16.56 (resultat på tävlingsdagar, lägger även skidor.json här direkt) och 20.37, Tennis 21.47 och 22.13, svenska lagen och United 23.11. Kopiering till webben 07.51, 20.51 och 23.51.
