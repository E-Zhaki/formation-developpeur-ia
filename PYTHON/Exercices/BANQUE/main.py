from PYTHON.Exercices.BANQUE.models import Banque, Compte

art = Banque()
art.load()

# art.ouvrir_compte("Jean", 500)
# art.ouvrir_compte("Julie", 100)

c1 = art.trouver(1)
c2 = art.trouver(2)

c1.solde = 56
print(c1.afficher())
# print(c2.afficher())

# art.virement(c1.numero, c2.numero, 70)


# print(c1.afficher())
# print(c2.afficher())

# art.sauvegarder()