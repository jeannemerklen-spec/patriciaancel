# patriciaancel.fr

Site de Patricia Ancel, sexologue clinicienne et hypnothérapeute à Montpellier.

## Organisation

- `source/` : la maquette de travail (page et photo). Les éléments marqués `data-draft` attendent une information et ne partent pas en ligne.
- `build.py` : génère la version en ligne à partir de `source/` (titre et balises pour Google, robots.txt, sitemap.xml, CNAME).
- branche `gh-pages` : la version en ligne, servie par GitHub Pages sur https://patriciaancel.fr.

## Mettre à jour le site

1. Modifier `source/index.html`.
2. Générer : `python3 build.py source/index.html dist` (nécessite `beautifulsoup4`).
3. Copier le contenu de `dist/` à la racine de la branche `gh-pages`, puis pousser.

Chaque modification est un commit : toute version antérieure se restaure depuis l'historique.

## Autour du site

- Domaine : patriciaancel.fr, chez OVH (renouvellement annuel en décembre). La zone DNS pointe vers GitHub Pages.
- Hébergement : GitHub Pages, gratuit.
