def trouver(stock: list[dict], reference: str) -> dict:
    """cherche un produit par sa référence"""
    reference = reference.upper()
    for produit in stock:
        if produit["reference"] == reference:
            return produit
    raise KeyError(reference)


def ajouter(stock: list[dict], reference: str, nom: str, categorie: str,
            prix: float, quantite: int, seuil: int) -> dict:
    """ajoute un produit"""
    reference = reference.upper()
    for p in stock:
        if p["reference"] == reference:
            raise ValueError("référence déjà utilisée")
    if prix <= 0 or quantite < 0 or seuil < 0:
        raise ValueError("valeurs invalides")
    produit = {
        "reference": reference,
        "nom": nom,
        "categorie": categorie,
        "prix": prix,
        "quantite": quantite,
        "seuil_alerte": seuil,
    }
    stock.append(produit)
    return produit


def rechercher(stock: list[dict], texte: str) -> list[dict]:
    """cherche dans le nom ou la catégorie"""
    texte = texte.lower()
    resultat = []
    for p in stock:
        if texte in p["nom"].lower() or texte in p["categorie"].lower():
            resultat.append(p)
    return resultat


def mouvement(stock: list[dict], reference: str, quantite: int) -> dict:
    """ajoute ou retire du stock"""
    produit = trouver(stock, reference)
    if produit["quantite"] + quantite < 0:
        raise ValueError("stock insuffisant")
    produit["quantite"] += quantite
    return produit


def supprimer(stock: list[dict], reference: str) -> None:
    """supprime un produit"""
    produit = trouver(stock, reference)
    stock.remove(produit)


def alertes(stock: list[dict]) -> list[dict]:
    """produits en alerte"""
    resultat = []
    for p in stock:
        if p["quantite"] <= p["seuil_alerte"]:
            resultat.append(p)
    return resultat