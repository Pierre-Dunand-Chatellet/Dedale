import os
import random
import tkinter as tk

# Codage des cases : 0 = passage, 1 = mur, 2 = sortie.
# Le départ est toujours la case en haut à gauche, la sortie celle en bas à droite.


def generer_dedale(lignes, colonnes):
    """Crée un dédale au hasard (un seul chemin entre deux cases).

    Parcours en profondeur avec une pile : depuis la case du sommet, on creuse
    vers une case voisine (à deux pas) encore murée ; s'il n'y en a plus, on dépile.
    """
    assert lignes % 2 == 1 and colonnes % 2 == 1, "dimensions impaires"
    grille = [[1] * colonnes for _ in range(lignes)]
    grille[0][0] = 0
    pile = [(0, 0)]
    while pile:
        r, c = pile[-1]
        voisins = []
        for dr, dc in ((0, 2), (0, -2), (2, 0), (-2, 0)):
            if 0 <= r + dr < lignes and 0 <= c + dc < colonnes and grille[r + dr][c + dc] == 1:
                voisins.append((dr, dc))
        if voisins:
            dr, dc = random.choice(voisins)
            grille[r + dr // 2][c + dc // 2] = 0
            grille[r + dr][c + dc] = 0
            pile.append((r + dr, c + dc))
        else:
            pile.pop()
    grille[lignes - 1][colonnes - 1] = 2
    return grille


def resoudre(grille):
    """Chemin le plus court du départ à la sortie (parcours en largeur avec une file).

    Renvoie la liste des cases (ligne, colonne), ou None s'il n'y a pas de chemin.
    """
    file = [(0, 0)]
    precedent = {(0, 0): None}
    while file:
        r, c = file.pop(0)
        if grille[r][c] == 2:
            chemin = []
            case = (r, c)
            while case is not None:
                chemin.append(case)
                case = precedent[case]
            return chemin[::-1]
        for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            v = (r + dr, c + dc)
            if (0 <= v[0] < len(grille) and 0 <= v[1] < len(grille[0])
                    and grille[v[0]][v[1]] != 1 and v not in precedent):
                precedent[v] = (r, c)
                file.append(v)
    return None


FOND, NOIR, BLANC, DOUX = "#eceff3", "#111111", "#ffffff", "#444a55"
BLEU, ROUGE = "#1f6feb", "#e5352b"
CORPS = ("Bahnschrift", 12)
GRAS = ("Bahnschrift", 12, "bold")
# valeur de la case : (couleur, nom dans la légende)
CASES = {0: (BLANC, "Passage"), 1: (NOIR, "Mur"), 2: (ROUGE, "Sortie")}


def afficher_dedale(lignes=11, colonnes=15):
    fenetre = tk.Tk()
    fenetre.title("Affichage du Dédale")
    icone = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icone.png")
    if os.path.exists(icone):
        fenetre.icone = tk.PhotoImage(file=icone)       # garder une référence, sinon l'image disparaît
        fenetre.iconphoto(True, fenetre.icone)
    fenetre.configure(bg=FOND, padx=28, pady=20)
    fenetre.resizable(False, False)

    taille_case = 36
    marge = 10                        # blanc entre le cadre et les murs du bord
    etat = {"grille": None, "solution": False}

    tk.Label(fenetre, text="Dédale", font=("Bahnschrift", 26, "bold"),
             bg=FOND, fg=NOIR).pack(anchor="w")

    choix = tk.Frame(fenetre, bg=FOND)
    choix.pack(anchor="w", pady=(10, 14))

    cadre = tk.Frame(fenetre, bg=FOND)
    cadre.pack(anchor="w")
    ombre = tk.Frame(cadre, bg=NOIR)
    canvas = tk.Canvas(cadre, bg=BLANC, highlightthickness=3, highlightbackground=NOIR,
                       width=colonnes * taille_case + 2 * marge,
                       height=lignes * taille_case + 2 * marge)
    ombre.place(x=6, y=6, relwidth=1, relheight=1, width=-6, height=-6)
    canvas.pack(padx=(0, 6), pady=(0, 6))

    def centre(r, c):
        return (c * taille_case + 3 + marge + taille_case / 2,
                r * taille_case + 3 + marge + taille_case / 2)

    def dessiner():
        grille = etat["grille"]
        canvas.delete("all")
        for r in range(len(grille)):
            for c in range(len(grille[0])):
                valeur = grille[r][c]
                couleur = CASES.get(valeur, ("gray", ""))[0]
                x1 = c * taille_case + 3 + marge
                y1 = r * taille_case + 3 + marge
                canvas.create_rectangle(x1, y1, x1 + taille_case, y1 + taille_case, fill=couleur,
                                        outline="#d5dae2" if valeur == 0 else couleur)
        if etat["solution"]:
            points = [p for case in resoudre(grille) for p in centre(*case)]
            canvas.create_line(points, fill=BLEU, width=8, capstyle="round", joinstyle="round")
        x, y = centre(0, 0)
        canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill=BLEU, outline=NOIR, width=2)
        b_solution.config(text="Cacher la solution" if etat["solution"] else "Montrer la solution",
                          bg=NOIR if etat["solution"] else BLANC,
                          fg=BLANC if etat["solution"] else NOIR,
                          activebackground=NOIR if etat["solution"] else FOND,
                          activeforeground=BLANC if etat["solution"] else NOIR)

    def basculer_solution():
        etat["solution"] = not etat["solution"]
        dessiner()

    def passer():
        etat["grille"] = generer_dedale(lignes, colonnes)
        etat["solution"] = False
        dessiner()

    def bouton(texte, commande):
        bordure = tk.Frame(choix, bg=NOIR, padx=3, pady=3)   # Windows ne dessine pas la bordure d'un Button
        bordure.pack(side="left", padx=(0, 10))
        b = tk.Button(bordure, text=texte, font=GRAS, relief="flat", bd=0, bg=BLANC, fg=NOIR,
                      padx=16, pady=6, width=17, cursor="hand2", command=commande)
        b.pack()
        return b

    b_solution = bouton("Montrer la solution", basculer_solution)
    b_passer = bouton("Passer", passer)
    b_passer.config(width=0)

    legende = tk.Frame(fenetre, bg=FOND)
    legende.pack(anchor="w", pady=(12, 0))
    elements = [(BLEU, "Départ")] + list(CASES.values())
    for couleur, nom in elements:
        tk.Frame(legende, bg=couleur, width=16, height=16, highlightthickness=2,
                 highlightbackground=NOIR).pack(side="left", padx=(0, 6))
        tk.Label(legende, text=nom, font=CORPS, bg=FOND, fg=DOUX).pack(side="left", padx=(0, 18))

    passer()
    fenetre.mainloop()


if __name__ == "__main__":
    afficher_dedale()
