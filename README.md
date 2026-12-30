# WMD Revenue Factory

Compare freelance projects by estimated hourly return after platform fees.
Local Python 3.10+ command-line tool. No packages, accounts or network required.

## Quick start / Démarrage

From the project directory, run / Depuis le dossier du projet, exécutez

```sh
python wmd.py example.csv
python -m unittest -v
```

| Project | After fees | Per hour |
| --- | ---: | ---: |
| CSV cleanup | 114.00 | 38.00 |
| Website | 270.00 | 22.50 |

Use one currency per UTF-8 CSV. Keep the header from example.csv.
Enter a nonnegative budget, positive hours and a fee percentage from 0 to 100.
Use a decimal point. Ties retain input order.

Le classement utilise le budget après commission divisé par le nombre d’heures.
Comptez aussi les échanges et les retouches dans votre estimation.
Utilisez une seule devise et un point pour les décimales. Les impôts, cotisations
et autres frais restent exclus. Les exemples sont fictifs.

## Contributing

Open an issue with synthetic inputs and expected results. Include a regression
test with fixes. Keep client information out of public issues and commits.

MIT license. See LICENSE.
