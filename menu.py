def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    gameState: dict = {
        "nom": nom,
        "vie": 12,
        "inventaire": [],
        "argent": 10
    }
    print(f"Bienvenue, {nom} ! , Vie : {gameState['vie']}\n")
    return gameState
