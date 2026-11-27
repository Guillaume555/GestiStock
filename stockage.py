import csv
import json
from datetime import datetime
from pathlib import Path

FICHIER = Path("data") / "stock.json"
EXPORT = Path("data") / "export_stock.csv"
JOURNAL = Path("data") / "journal.log"
IMPORT = Path("import_fournisseur.csv")
CHAMPS = ["reference", "nom", "categorie", "prix", "quantite", "seuil_alerte"]


def charger() -> list[dict]:
    """charge le stock json"""
    if not FICHIER.exists():
        return []
    with open(FICHIER, "r", encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(stock: list[dict]) -> None:
    """sauvegarde le stock dans json"""
    FICHIER.parent.mkdir(exist_ok=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(stock, f, ensure_ascii=False, indent=4)


def exporter_csv(stock: list[dict]) -> None:
    """écrit le stock dans un csv"""
    EXPORT.parent.mkdir(exist_ok=True)
    with open(EXPORT, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CHAMPS, delimiter=";")
        writer.writeheader()
        writer.writerows(stock)


def lire_csv(chemin: Path = IMPORT) -> list[dict]:
    """lit un csv fournisseur"""
    with open(chemin, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def journaliser(action: str, reference: str, detail: str = "") -> None:
    """ajoute une ligne au journal"""
    JOURNAL.parent.mkdir(exist_ok=True)
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    morceaux = [date, action, reference]
    if detail:
        morceaux.append(detail)
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(" | ".join(morceaux) + "\n")


if __name__ == "__main__":
    stock = charger()
    print(len(stock), "produits")
    sauvegarder(stock)