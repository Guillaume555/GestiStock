from produits import (ajouter, alertes, importer, mouvement, rechercher,
                      statistiques, supprimer, trier)


def faire_stock() -> list[dict]:
    """petit stock pour les tests"""
    return [
        {"reference": "CAF-001", "nom": "Café", "categorie": "Épicerie", "prix": 4.9, "quantite": 30, "seuil_alerte": 10},
        {"reference": "SAV-004", "nom": "Savon", "categorie": "Hygiène", "prix": 3.2, "quantite": 4, "seuil_alerte": 5},
    ]


def test_ajouter() -> None:
    """test de ajouter"""
    stock = faire_stock()
    ajouter(stock, "bou-009", "Bougie", "Maison", 12.5, 6, 2)
    assert len(stock) == 3
    assert stock[2]["reference"] == "BOU-009"
    try:
        ajouter(stock, "CAF-001", "Autre", "Épicerie", 1.0, 1, 1)
        assert False, "doublon accepté"
    except ValueError:
        pass
    try:
        ajouter(stock, "ZZZ-001", "Gratuit", "Divers", 0, 1, 1)
        assert False, "prix 0 accepté"
    except ValueError:
        pass


def test_mouvement() -> None:
    """test de mouvement"""
    stock = faire_stock()
    assert mouvement(stock, "CAF-001", 20)["quantite"] == 50
    assert mouvement(stock, "SAV-004", -4)["quantite"] == 0
    try:
        mouvement(stock, "CAF-001", -999)
        assert False, "sortie trop grande acceptée"
    except ValueError:
        pass
    try:
        mouvement(stock, "XXX-000", 1)
        assert False, "référence inconnue acceptée"
    except KeyError:
        pass


def test_rechercher_alertes() -> None:
    """test de rechercher et alertes"""
    stock = faire_stock()
    assert len(rechercher(stock, "CAFÉ")) == 1
    assert rechercher(stock, "hyg")[0]["reference"] == "SAV-004"
    assert rechercher(stock, "zzz") == []
    assert len(alertes(stock)) == 1
    mouvement(stock, "SAV-004", 1)
    assert len(alertes(stock)) == 1
    mouvement(stock, "SAV-004", 1)
    assert alertes(stock) == []


def test_supprimer() -> None:
    """test de supprimer"""
    stock = faire_stock()
    supprimer(stock, "caf-001")
    assert len(stock) == 1
    try:
        supprimer(stock, "CAF-001")
        assert False, "suppression d'un produit absent"
    except KeyError:
        pass


def test_stats_tri() -> None:
    """test de statistiques et trier"""
    stock = faire_stock()
    s = statistiques(stock)
    assert s["nombre"] == 2
    assert round(s["valeur"], 2) == 159.8
    assert s["par_categorie"] == {"Épicerie": 1, "Hygiène": 1}
    assert trier(stock, "prix")[0]["reference"] == "SAV-004"
    assert statistiques([])["plus_cher"] is None


def test_importer() -> None:
    """test de importer"""
    stock = faire_stock()
    lignes = [
        {"reference": "CAF-001", "nom": "Café", "categorie": "Épicerie", "prix": "4.90", "quantite": "10", "seuil_alerte": "5"},
        {"reference": "NEW-001", "nom": "Neuf", "categorie": "Divers", "prix": "2.50", "quantite": "3", "seuil_alerte": "1"},
        {"reference": "BAD-001", "nom": "Mauvais", "categorie": "Divers", "prix": "deux", "quantite": "3", "seuil_alerte": "1"},
        {"reference": "", "nom": "Sans ref", "categorie": "Divers", "prix": "1", "quantite": "5", "seuil_alerte": "1"},
    ]
    ajoutes, maj, erreurs = importer(stock, lignes)
    assert (ajoutes, maj, len(erreurs)) == (1, 1, 2)
    assert stock[0]["quantite"] == 40


if __name__ == "__main__":
    test_ajouter()
    test_mouvement()
    test_rechercher_alertes()
    test_supprimer()
    test_stats_tri()
    test_importer()
    print("tous les tests passent")