# Dédale

![Aperçu du projet](apercu.png)

Des dédales créés au hasard, affichés dans une fenêtre Tkinter. Une grille est
une liste de listes : `0` passage, `1` mur, `2` sortie. Le départ est en haut à
gauche, la sortie en bas à droite.

- `generer_dedale(lignes, colonnes)` creuse le dédale par un parcours en
  profondeur avec une pile : il n'y a qu'un seul chemin entre deux cases.
- `resoudre(grille)` trouve le plus court chemin vers la sortie par un parcours
  en largeur avec une file.

Le bouton « Montrer la solution » trace ce chemin, « Passer » crée un nouveau
dédale.

**Qui a écrit quoi :** le codage des grilles et la première fonction
d'affichage sont de moi. La génération, la résolution et l'interface ont été
écrites par une IA (Claude).

## Lancer

```bash
python laby.py
```

Tkinter est fourni avec Python. L'interface utilise la police Bahnschrift
(Windows) ; ailleurs, une autre police la remplace.

---

Pierre Dunand-Chatellet — [tous mes projets](https://dunandchatellet.fr/projets.html)
