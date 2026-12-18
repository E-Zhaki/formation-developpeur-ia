from operations import afficher_stock, ajouter_produit, supprimer_produit
from saisie import saisir_prix, saisir_quantite, saisir_id

from pathlib import Path
import json

DOSSIER = Path(__file__).parent
FICHIER = DOSSIER / "data" / "stock.json"

def sauvegarder(stock):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(stock, f, ensure_ascii=False, indent=4)


def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

stock = charger()


def creer_produit():
    return {}

while True:
    print("\n\t=== Gestion de stock ===")
    print("1. Afficher le stock")
    print("2. Ajouter un produit")
    print("3. Modifier un produit")
    print("4. Supprimer un produit")
    print("5. Quitter Votre choix :")

    choix = input("Votre choix: ")

    if choix == "1":
        afficher_stock(stock)

    elif choix == "2":
        nom = input("Nom produit:").strip()
        if nom == "":
            print("Le nom ne doit pas être vide !")
            continue
        
        prix = saisir_prix()
        if prix is None:
            print("Le prix est invalide !")
            continue

        quantite = saisir_quantite()
        if quantite is None:
            print("La quantité est invalide !")
            continue
        ajouter_produit(stock, nom, prix, quantite)
        sauvegarder(stock)

    elif choix == "4":
        id = saisir_id()
        if id is None:
            prix("Id invalide !")
            continue
        if supprimer_produit(stock, id):
            print("Produit supprimé !")
            sauvegarder(stock)
        else:
            print("Aucun produit supprimé !")

    elif choix == "5":
        print(" A bientot")
        break
