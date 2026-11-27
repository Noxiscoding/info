from OUTILS.mauvais_choix import mauvais_choix


def page7 (gamestate: dict) -> int :
    res: int = -2
    print("La manifestation est bien plus grande qu'au début. De nombreux manifestants tu ont rejoins. tu défilez avec fierté auprès de vos amis et êtes heureux d'être sorti aujoud'hui pour défendre vos droits. \n \n Mais, arrivé à la place de la Bastille, tu entendez des hurlements ; les CRS chargent. \n C'est la panique ; tout le monde essaie de s'enfuir et tu ne voyez plus vos amis. \n \n tu parvenez à tu enfuir avec difficulté et retrouer un groupe de manisfestants réunni près d'un feu de poubelle.\n tu avez subis de nombreux chocs dont un à la tête particculièrement violent. \n Si tu ne possédez pas de casque, tu perdez 5 points de vie.")
    gamestate["vie"] -= 5
    if "casque" in gamestate["inventaire"]:
        gamestate["vie"] += 5
    print ("Il te reste ", gamestate["vie"]," points de vie.")
    print ("Si tu possédes des bandages tu les utilises pour regagner 2 points de vie.")
    if "bandages" in gamestate["inventaire"]:
        gamestate["vie"] += 2
        print ("Il te reste maintenant ", gamestate["vie"]," points de vie.")
    print ("Tu es seul et tu as été séparés de vos amis. \n Tu veux bien évidemment les retrouver mais tu veux également te venger ; les CRS t'ont blesser et séparé de tes amis. \n \n Tu as maintenant 2 choix qui s'offre à toi : \n 1- Chercher un moyen de te venger de la police \n 2- Essayer de retrouver tes amis")
    while res != 9 and res != 10:
        res = int(input("Que choisis tu ?")) + 8
        if res != 9 and res != 10:
            mauvais_choix ()
    return res
