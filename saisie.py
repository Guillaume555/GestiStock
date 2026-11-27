def demander_entier(message: str, minimum: int | None = None) -> int:
    """Demande et redemande tant que la saisie est invalide"""
    while True:
        texte = input(message).strip()
        try:
            valeur = int(texte)
        except ValueError:
            print("Il faut un nombre entier.")
            continue
        if minimum is not None and valeur < minimum:
            print(f"Le nombre doit être au moins {minimum}.")
            continue
        return valeur

def demander_reel(message: str) -> float:
    """demande un nombre sup a 0 et redemande tant que la saisie est invalide"""
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            valeur = float(texte)
        except ValueError:
            print("Il faut un nombre, par exemple 4.90")
            continue
        if valeur <= 0:
            print("Le prix doit être plus grand que 0.")
            continue
        return valeur

def demander_oui_non(message: str) -> bool:
    """demande o ou n et redemande tant que la saisie est invalide"""
    while True:
        texte = input(message + " (o/n) : ").strip().lower()
        if texte in ("o", "oui"):
            return True
        if texte in ("n", "non"):
            return False
        print("Réponds par o ou n.")

def demander_texte(message: str) -> str:
    """demande et redemande un texte tant qu'il est vide"""
    while True:
        texte = input(message).strip()
        if texte:
            return texte
        print("Ce champ ne peut pas être vide.")



if __name__ == "__main__":
    print(demander_reel("Prix : "))