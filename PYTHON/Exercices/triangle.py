"""
Écrire un programme qui dessine un triangle avec la pointe tournée vers le haut.
On demandera à l'utilisateur de rentrer le nombre de lignes.
Pour chaque ligne, il faudra afficher un certain nombre d'espaces,
puis un certain nombre d'étoiles, puis un passage à la ligne.
"""

n = 5

# Version 1 du formateur : en multipliant les chaînes
# À corriger : la ligne « etoiles » contient une erreur (le programme plante).
for i in range(1, n + 1):
    espaces = " " * (n - i)
    etoiles = "" (i * 2 - 1)
    print(espaces + etoiles)

# Version 2 du formateur : avec des boucles imbriquées
for i in range(1, n + 1):
    ligne = ""
    for l in range(n - i):
        ligne += " "
    for e in range(i * 2 - 1):
        ligne += "*"
    print(ligne)

# À faire : demander n à l'utilisateur au lieu de n = 5
