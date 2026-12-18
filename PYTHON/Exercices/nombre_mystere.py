"""
Le nombre mystère

Le programme choisit un nombre entre 1 et 50 (random.randint).
Le joueur a 5 essais. À chaque essai, affiche « Plus grand » ou « Plus petit ».
À la fin, affiche « Gagné en X essais » ou « Perdu, c'était N ».
"""

# Correction du formateur
import random

nb_mystere = random.randint(1, 50)
gagne = False

for essai in range(1, 6):
    c = int(input(f"Essai {essai}/5 : "))

    if c == nb_mystere:
        print(f"Gagné en {essai} essais")
        gagne = True
        break
    elif c < nb_mystere:
        print("Plus grand")
    else:
        print("Plus petit")

if not gagne:
    print(f"Perdu! le nombre mystère c'était {nb_mystere}")
