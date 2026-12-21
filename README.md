# mariannevanleeuwen.com

Statische site van Marianne van Leeuwen: *Groeikracht voor wereldverbeteraars*. Geen WordPress, geen database, geen plugins: alleen HTML en één stylesheet.

## Live zetten op Render
In `render.yaml` staat alles klaar. In Render: **New → Blueprint** en kies deze repository. Render draait `python3 build.py --render` en zet de map `public/` online. Elke push naar `main` wordt automatisch gedeployed, en elke pull request krijgt een eigen preview-link.

Oude WordPress-adressen sturen op Render permanent (301) door; die regels staan onderaan `render.yaml`. Het eigen domein staat er klaar maar uitgezet (`domains:`). Zet het aan zodra de site live mag, en laat dan de DNS naar Render wijzen.

Elders hosten kan ook: upload de map `dist/` naar een willekeurige statische host.

## Lokaal bekijken
```bash
python3 build.py
python3 -m http.server 8080 --directory dist
```
Open daarna http://localhost:8080.

## Een artikel toevoegen of aanpassen
1. Maak of bewerk een bestand in `content/posts/<url-naam>.html`:
   ```
   title: Titel van het artikel
   date: 2027-01-15
   cat: duurzaamheid
   ---
   <p>Eerste alinea…</p>
   ```
   - Onderwerpen: `duurzaamheid`, `data`, `innovatie`, `samenleving`.
   - Optioneel `sort: 2019-06-07` onder `date:` om een artikel op zijn plek in de lijst te houden als je de datum verandert.
2. Draai `python3 build.py` (Python 3.8+, geen extra pakketten).
3. Upload `dist/` opnieuw.

Artikelen die van de site af zijn staan in `content/_archief/` en worden niet meegenomen.

## Waar staat wat
- `build.py`: teksten van de homepage, Over mij, Contact, de onderwerpen en de verwijzing naar solongcovid.nl (`EXTERN`).
- `assets/style.css`: kleuren en opmaak (rood `#EA3333`, zacht `#EFEDE8`, Georgia). Zelfde opzet als solongcovid.nl.

## URL's
De artikel-URL's zijn dezelfde als op de oude WordPress-site, net als `/category/<onderwerp>/`. Oude adressen sturen door:
- `/example-page/` → `/over-mij/`
- `/category/uncategorized/`, `/category/fietsen/`, `/category/ondernemen/` → `/onderwerpen/`
- `/iedereen-op-de-fiets/`, `/groene-revolutie/` → homepage
