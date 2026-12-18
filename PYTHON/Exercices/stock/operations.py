
def  afficher_stock(stock):
    if len(stock) == 0:
        print("stock vide !")
        return

    print()
    for produit in stock:
        print(f"{produit["id"]} | {produit["nom"]} \t| {produit["prix"]} € \t| {produit["quantite"]}")



def ajouter_produit(stock, nom, prix, quantite):
    nouvel_id = max( (p["id"] for p in stock), default=0 ) + 1

    produit = {"id": nouvel_id, "nom": nom, "prix": prix, "quantite": quantite}
    stock.append(produit)

    return produit



def rechercher_produit(stock, id):
    # for p in stock:
    #     if p["id"] == id:
    #         return p
    
    # return None
    return next((p for p in stock if p["id"] == id), None)


def supprimer_produit(stock, id):
    produit = rechercher_produit(stock, id)

    if produit is None:
        return False
    stock.remove(produit)
    return True 