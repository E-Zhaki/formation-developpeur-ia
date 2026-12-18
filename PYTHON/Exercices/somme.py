'''
Calculer la somme d'une suite de nombres entiers saisis au clavier.
Le calcul s'arrête lors de la saisie du nombre zéro.
'''

def somme():
    s = 0
    n = 1
    while n != 0:
        n = int(input("Choisissez un nombre entier : "))
        s = s + n
    return s

print(somme())
