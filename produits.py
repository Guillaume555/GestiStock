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


def statistiques(stock: list[dict]) -> dict:
    """calcule les stats du stock"""
    valeur = 0.0
    par_categorie = {}
    for p in stock:
        valeur += p["prix"] * p["quantite"]
        cat = p["categorie"]
        par_categorie[cat] = par_categorie.get(cat, 0) + 1
    plus_cher = max(stock, key=lambda p: p["prix"]) if stock else None
    return {
        "nombre": len(stock),
        "valeur": valeur,
        "par_categorie": par_categorie,
        "plus_cher": plus_cher,
        "categories": set(p["categorie"] for p in stock),
    }


def trier(stock: list[dict], critere: str) -> list[dict]:
    """trie par nom, prix ou quantite"""
    if critere == "nom":
        return sorted(stock, key=lambda p: p["nom"].lower())
    if critere in ("prix", "quantite"):
        return sorted(stock, key=lambda p: p[critere])
    raise ValueError("critère inconnu")


def importer(stock: list[dict], lignes: list[dict]) -> tuple[int, int, list[str]]:
    """ajoute ou met à jour les produits d'un import"""
    ajoutes = 0
    mis_a_jour = 0
    erreurs = []
    for i, ligne in enumerate(lignes, start=2):
        try:
            reference = ligne["reference"].strip().upper()
            nom = ligne["nom"].strip()
            categorie = ligne["categorie"].strip()
            if not reference or not nom or not categorie:
                raise ValueError("champ vide")
            prix = float(ligne["prix"].replace(",", "."))
            quantite = int(ligne["quantite"])
            seuil = int(ligne["seuil_alerte"])
            if prix <= 0 or quantite < 0 or seuil < 0:
                raise ValueError("valeur invalide")
        except (ValueError, KeyError, AttributeError):
            erreurs.append(f"ligne {i} ignorée ({ligne.get('reference') or 'sans référence'})")
            continue
        try:
            produit = trouver(stock, reference)
            produit["quantite"] += quantite
            mis_a_jour += 1
        except KeyError:
            ajouter(stock, reference, nom, categorie, prix, quantite, seuil)
            ajoutes += 1
    return ajoutes, mis_a_jour, erreurs