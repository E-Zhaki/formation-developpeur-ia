def saisir_prix():
    try:
        prix = float(input("Prix : "))
    except ValueError:
        return None

    if prix <= 0:
        return None
    return prix


def saisir_quantite():
    try:
        qtt = int(input("Quantité : "))
    except ValueError:
        return None

    if qtt < 0:
        return None
    return qtt


def saisir_id():
    try:
        return int(input("id du produit:"))
    except ValueError:
        return None