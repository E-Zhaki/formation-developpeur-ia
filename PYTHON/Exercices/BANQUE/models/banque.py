from PYTHON.Exercices.BANQUE.models.compte import Compte

from pathlib import Path
import json

FICHIER = Path(__file__).parent.parent / "data" / "banque.json"

class Banque:
    def __init__(self):
        self.comptes: list[Compte] = []
        self.next_num = 1

    def ouvrir_compte(self, titulaire, depot_init = 0):
        compte = Compte(self.next_num, titulaire)
        if depot_init > 0:
            compte.deposer(depot_init)

        self.comptes.append(compte)
        self.next_num += 1
        return compte

    def trouver(self, num: int) -> Compte | None:
        """prend en param un entier et renvoi un compte"""
        #return next( (compte for compte in self.comptes if compte.numero == num), None )
        for compte in self.comptes:
            if compte.numero == num:
                return compte
        return None


    def virement(self, num_source, num_dest, montant) -> True:
        source = self.trouver(num_source)
        dest = self.trouver(num_dest)

        if source is None or dest is None:
            raise ValueError("compte introuvable")
        source.retirer(montant)
        dest.deposer(montant)
        return True

    def total(self) -> float:
        total = 0
        for compte in self.comptes:
            total += compte.solde
        return total
        # return sum((compte.solde for compte in self.comptes))

    
    def sauvegarder(self):
        # donnees = []
        # for compte in self.comptes:
        #     dict = compte.to_dict()
        #     donnees.append(dict)
        donnees = [compte.to_dict() for compte in self.comptes]
        with open(FICHIER, "w", encoding="utf-8") as f:
            json.dump(donnees, f, indent=4, ensure_ascii=False)


    def load(self):
        try:
            with open(FICHIER, "r", encoding="utf-8") as f:
                donnees = json.load(f)
        except FileNotFoundError:
            return []
        self.comptes = [Compte.from_dict(d) for d in donnees]
        # for d in donnees:
        #     compte = Compte(int(d["numero"]), d["titulaire"], d["solde"])
        #     self.comptes.append(compte)