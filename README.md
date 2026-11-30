<img src="logo.svg" width="96" alt="Logo : un mini labyrinthe">

# Dédale

![Aperçu du projet](apercu.png)

Des dédales créés au hasard, affichés dans une fenêtre, avec leur solution. Le
projet est parti d'un TP de Terminale NSI où l'on représentait un dédale par une
liste de listes, puis où on l'affichait avec Tkinter.

## Comment ça marche

Une grille est une liste de listes de nombres : `0` passage, `1` mur, `2` sortie.
`grille[r][c]` est la case de la ligne `r` et de la colonne `c`. Le départ est en
haut à gauche, la sortie en bas à droite.

```python
[[0, 1, 0, 0, 0],
 [0, 1, 0, 1, 0],
 [0, 0, 0, 1, 2]]
```

**Créer un dédale** : `generer_dedale(lignes, colonnes)` part d'une grille pleine
de murs et la creuse par un **parcours en profondeur avec une pile**. Depuis la
case du sommet de la pile, on choisit au hasard une case voisine (à deux pas)
encore murée, on abat le mur entre les deux et on empile la nouvelle case. Quand
une case n'a plus de voisine murée, on la dépile pour revenir en arrière. Quand
la pile est vide, toutes les cases ont été visitées. Le dédale n'a alors qu'un
seul chemin entre deux cases. Les dimensions doivent être impaires.

**Trouver la sortie** : `resoudre(grille)` fait un **parcours en largeur avec une
file**. On part du départ, on enfile ses voisins, puis les voisins des voisins…
Chaque case retient d'où l'on vient (`precedent`). Dès que la sortie est atteinte,
on remonte ces liens jusqu'au départ : c'est le plus court chemin. La fonction
renvoie `None` si la sortie est inaccessible.

## Mode d'emploi

- À l'ouverture, un dédale de 11 × 15 cases est créé.
- **Montrer la solution** trace le chemin en bleu, du rond bleu (départ) à la
  case rouge (sortie). Le même bouton la cache.
- **Passer** crée un nouveau dédale et cache la solution.
- Pour une autre taille, changer la dernière ligne du fichier :
  `afficher_dedale(21, 31)` (deux nombres impairs).

## Captures

| Un dédale neuf | Après « Passer » |
| --- | --- |
| ![Dédale neuf](captures/nouveau.png) | ![Après Passer](captures/passer.png) |

## Ce que j'ai appris

Le plus dur a été l'affichage : passer d'une case `grille[r][c]` à un rectangle
dans le Canvas. La ligne `r` donne la position verticale (`y`) et la colonne `c`
la position horizontale (`x`), pas l'inverse, et chaque case commence à
`c * taille_case` et `r * taille_case`.

## Qui a écrit quoi

Le codage des grilles et la première fonction d'affichage sont de moi. La
génération, la résolution et l'interface (boutons, solution, légende) ont été
écrites par une IA (Claude). Le logo (un mini labyrinthe, départ en rond, sortie
en croix) est dessiné par moi et mis en SVG par l'IA ; `icone.png` en est la
version pour la fenêtre.

## Lancer

```bash
python laby.py
```

Tkinter est fourni avec Python. Garder `icone.png` à côté du programme pour
l'icône de la fenêtre. L'interface utilise la police Bahnschrift
(Windows) ; ailleurs, une autre police la remplace.

---

Pierre Dunand-Chatellet — [tous mes projets](https://dunandchatellet.fr/projets.html)
