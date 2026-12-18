class Compte:

    def __init__(self, numero: int, titulaire: str, solde = 0):
        self.numero = numero
        self.titulaire = titulaire
        self.solde = solde


    @property
    def solde(self):
        self._solde

    @solde.setter
    def solde(self, valeur):
        if valeur < 0:
            raise ValueError("Le montant doit être positif")
        self._solde = valeur

    def deposer(self, montant: float) -> True:
        if montant <= 0:
            raise ValueError("Le montant doit être positif")

        self.solde += montant
        return True

    def retirer(self, montant) -> True:
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        if self.solde < montant:
            raise ValueError("Solde insuffisant")

        self.solde -= montant
        return True

    def afficher(self) -> str:
        return f"Compte n° {self.numero} - {self.titulaire} : {self._solde} €."


    def to_dict(self):
        return {
            "numero": self.numero,
            "titulaire": self.titulaire,
            "solde": self._solde
        }


    @classmethod
    def from_dict(cls, donnees):
        return cls(**donnees)