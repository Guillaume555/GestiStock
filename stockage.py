import json
from pathlib import Path

FICHIER = Path("data") / "stock.json"


def charger() -> list[dict]:
    """charge le stock depuis le json"""
    if not FICHIER.exists():
        return []
    with open(FICHIER, "r", encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(stock: list[dict]) -> None:
    """sauvegarde le stock dans le json"""
    FICHIER.parent.mkdir(exist_ok=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(stock, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    stock = charger()
    print(len(stock), "produits")
    sauvegarder(stock)