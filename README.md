# Cucina giapponese tradizionale

Blog statico in italiano, pubblicato su https://cucina-giapponese-tradizionale.github.io/.

## Aggiornare le ricette

1. Modificare `data/recipes.json` e aggiungere le fotografie in `assets/images/`.
2. Eseguire `python3 scripts/build.py` (nessuna dipendenza esterna).
3. Includere nel commit sia i dati sia le pagine HTML generate.

Per aggiungere le foto del prodotto finito, sostituire `cover` e `cover_alt` nella ricetta e rimuovere o aggiornare l’etichetta «In preparazione» nel template della homepage.

Le foto documentano la preparazione del 5 dicembre 2026. La foto `dashi-kombu-ai.webp` è stata modificata con AI per aggiungere il kombu, come indicato nella didascalia. Le dosi del paitan sono quelle corrette comunicate dopo la prima fotografia. La filtrazione finale del paitan è stata aggiunta come passaggio conclusivo della ricetta.

## GitHub Pages

In Settings → Pages: selezionare **Deploy from a branch**, ramo **main**, cartella **/ (root)**, quindi **Save**. Le pagine sono già generate; `.nojekyll` disattiva Jekyll.
