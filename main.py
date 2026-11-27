from produits import (ajouter, alertes, importer, mouvement, rechercher,
                      statistiques, supprimer, trier, trouver)
from saisie import demander_entier, demander_oui_non, demander_reel, demander_texte
from stockage import (charger, exporter_csv, journaliser, lire_csv,
                      sauvegarder)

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


def afficher_stats(s: dict) -> None:
    """affiche les stats"""
    print("Nombre de produits :", s["nombre"])
    print(f"Valeur du stock : {s['valeur']:.2f} €")
    print("Produits par catégorie :")
    for categorie, nb in s["par_categorie"].items():
        print(f"  {categorie} : {nb}")
    cher = s["plus_cher"]
    print(f"Plus cher : {cher['nom']} ({cher['prix']:.2f} €)")
    print("Catégories :", ", ".join(sorted(s["categories"])))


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
                produit = ajouter(stock, reference, nom, categorie, prix, quantite, seuil)
                sauvegarder(stock)
                journaliser("AJOUT", produit["reference"], str(quantite))
                print("Produit ajouté")
            except ValueError as e:
                print("Erreur :", e)
        elif choix == "2":
            print("Trier par : 1 nom, 2 prix, 3 quantité (Entrée = pas de tri)")
            tri = input("Tri : ").strip()
            criteres = {"1": "nom", "2": "prix", "3": "quantite"}
            if tri in criteres:
                afficher_produits(trier(stock, criteres[tri]))
            else:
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
                action = "ENTREE" if quantite > 0 else "SORTIE"
                journaliser(action, produit["reference"], f"{quantite:+d}")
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
                    journaliser("SUPPRESSION", produit["reference"])
                    print("Produit supprimé")
        elif choix == "6":
            afficher_produits(alertes(stock), "Aucun produit en alerte")
        elif choix == "7":
            if stock:
                afficher_stats(statistiques(stock))
            else:
                print("Stock vide")
        elif choix == "8":
            exporter_csv(stock)
            print("Export fait dans data/export_stock.csv")
        elif choix == "9":
            try:
                lignes = lire_csv()
            except FileNotFoundError:
                print("import_fournisseur.csv introuvable")
            else:
                ajoutes, maj, erreurs = importer(stock, lignes)
                for e in erreurs:
                    print(e)
                sauvegarder(stock)
                resume = f"{ajoutes} ajoutés, {maj} mis à jour, {len(erreurs)} ignorés"
                journaliser("IMPORT", "import_fournisseur.csv", resume)
                print(resume)
        else:
            print("Choix inconnu")


if __name__ == "__main__":
    main()