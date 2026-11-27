from produits import ajouter, alertes, mouvement, rechercher, supprimer, trouver
from saisie import demander_entier, demander_oui_non, demander_reel, demander_texte
from stockage import charger, sauvegarder

MENU = """
===== GestiStock =====
1. Ajouter un produit
2. Lister les produits
3. Rechercher un produit
4. Entrée / sortie de stock
5. Supprimer un produit
6. Produits en alerte
7. Statistiques
8. Exporter en CSV
9. Importer un CSV
0. Quitter
"""


def afficher_produits(produits: list[dict], message_vide: str = "Stock vide") -> None:
    """affiche les produits en tableau"""
    if not produits:
        print(message_vide)
        return
    print(f"{'Réf':<10}{'Nom':<25}{'Catégorie':<14}{'Prix':>10}{'Qté':>6}")
    print("-" * 65)
    for p in produits:
        print(f"{p['reference']:<10}{p['nom']:<25}{p['categorie']:<14}{p['prix']:>8.2f} €{p['quantite']:>6}")


def main() -> None:
    """lance le menu"""
    stock = charger()
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            break
        elif choix == "1":
            reference = demander_texte("Référence : ")
            nom = demander_texte("Nom : ")
            categorie = demander_texte("Catégorie : ")
            prix = demander_reel("Prix : ")
            quantite = demander_entier("Quantité : ", 0)
            seuil = demander_entier("Seuil d'alerte : ", 0)
            try:
                ajouter(stock, reference, nom, categorie, prix, quantite, seuil)
                sauvegarder(stock)
                print("Produit ajouté")
            except ValueError as e:
                print("Erreur :", e)
        elif choix == "2":
            afficher_produits(stock)
        elif choix == "3":
            texte = demander_texte("Recherche : ")
            afficher_produits(rechercher(stock, texte), "Aucun résultat")
        elif choix == "4":
            reference = demander_texte("Référence : ")
            quantite = demander_entier("Quantité (+20 ou -5) : ")
            try:
                produit = mouvement(stock, reference, quantite)
                sauvegarder(stock)
                print("Nouveau stock :", produit["quantite"])
            except KeyError:
                print("Référence introuvable")
            except ValueError as e:
                print("Erreur :", e)
        elif choix == "5":
            reference = demander_texte("Référence : ")
            try:
                produit = trouver(stock, reference)
            except KeyError:
                print("Référence introuvable")
            else:
                if demander_oui_non(f"Supprimer {produit['nom']} ?"):
                    supprimer(stock, reference)
                    sauvegarder(stock)
                    print("Produit supprimé")
        elif choix == "6":
            afficher_produits(alertes(stock), "Aucun produit en alerte")
        else:
            print("Pas encore fait ou choix inconnu.")


if __name__ == "__main__":
    main()