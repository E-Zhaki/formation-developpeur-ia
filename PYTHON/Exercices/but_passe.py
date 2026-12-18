"""
Pour les nombres de 1 à 30,
affiche « But » si le nombre est multiple de 3,
« Passe » s'il est multiple de 5,
« But-Passe » s'il est multiple des deux,
sinon le nombre lui-même.
"""

# Version 1 du formateur : conditions imbriquées
# for i in range(1, 31):
#     if i % 3 == 0:
#         if i % 5 == 0:
#             print("But-Passe")
#         else:
#             print("But")
#     elif i % 5 == 0:
#         print("Passe")
#     else:
#         print(i)

# Version 2 du formateur : avec and
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("But-Passe")
    elif i % 3 == 0:
        print("But")
    elif i % 5 == 0:
        print("Passe")
    else:
        print(i)

# Version 3 du formateur : ternaire sur une ligne
# for i in range(1, 31):
#     print(
#         "but-passe"
#         if i % 3 == 0 and i % 5 == 0
#         else ("but" if i % 3 == 0 else "passe" if i % 5 == 0 else i)
#     )
