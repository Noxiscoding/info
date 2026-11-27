def page1 (gamestate: dict) -> int :
    res: int = -2
    print("Ton réveil sonne, il est 6 heures du matin. Tu te lèves pour te préparer à la dure journée qui s'annonce.\n Car aujourd'hui n'est pas une journée comme les autres : nous sommes le 17 octobre, jour aussi bien attendu que redouté.\n En effet, des grandes manifestations vont avoir lieues dans toute la France, qui seront sûrement accompagnées de beaucoup de violence.\n Beaucoup préfèrent rester chez eux pour éviter tout problème. Mais pas toi car toi, tu vas aller manifester. \n Tu dois donc te préparer à toute éventualité pour être sûr de rentrer sain et sauf chez toi ce soir. Mais tes potes t'appellent ; ils t'attendent déjà. \n Vite ! Tu dois te presser et tu n'as plus le temps de te préparer ! Tu as juste le temps d'attrapper l'un des deux objets suivants ;\n 1: des gants de protection\n 2: un sandwich\n 3: un kit de permier secours\n 4: une cagoule \n 5: lunettes de protection")
    objet1: str = ""
    objet2: str = ""
    while objet1 != "1" and objet1 != "gants de protection" and objet1 != "2" and objet1 != "sandwich" and objet1 != "3" and objet1 != "kit de secours" and objet1 != "4" and objet1 != "cagoule" and objet1 != "5" and objet1 != "lunettes de protection":
        objet1 =input("Quel est le premier objet que tu prends?")
        if objet1 == "1" or objet1 == "gants de protection" :
            gamestate["inventaire"].append( "gants de protection")
        elif objet1 == "2" or objet1 == "sandwich":
            gamestate["inventaire"].append ("sandwich")
        elif objet1 == "3" or objet1 == "kit de secours":
            gamestate["inventaire"].append ("kit de secours")
        elif objet1 == "4" or objet1 == "cagoule":
            gamestate["inventaire"].append ("cagoule")
        elif objet1 == "5" or objet1 == "lunettes de protection":
            gamestate["inventaire"].append ("lunettes de protection")
        else :
            print ("Cas non prévu, contente toi de mettre le numéro de l'objet que tu veux prendre avec toi")
    while objet2 != "1" and objet2 != "gants de protection" and objet2 != "2" and objet2 != "sandwich" and objet2 != "3" and objet2 != "kit de secours" and objet2 != "4" and objet2 != "cagoule" and objet2 != "5" and objet2 != "lunettes de protection":
        objet2 = input("Et le second ?")
        if objet2 == "1" or objet2 == "gants de protection" :
            gamestate["inventaire"].append ("gants de protection")
        elif objet2 == "2" or objet2 == "sandwich":
            gamestate["inventaire"].append ("sandwich")
        elif objet2 == "3" or objet2 == "3" or objet2 == "kit de secours":
            gamestate["inventaire"].append ("kit de secours")
        elif objet2 == "4" or objet2 == "cagoule":
            gamestate["inventaire"].append ("cagoule")
        elif objet2 == "5" or objet2 == "lunettes de protection":
            gamestate["inventaire"].append ("lunettes de protection")
        else :
            print ("Cas non prévu, contente toi de mettre le numéro de l'objet que tu veux prendre avec toi")
    print ("Tu descends maintenant dans la rue retrouve tes amis. Tu es le dernier et ils te pressent ; il faut partir la manifestation va bientôt commencer")
    res = 2
    return res
