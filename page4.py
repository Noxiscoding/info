def page4 (gamestate: dict) -> int :
    res: int = -2
    print("Vous voici enfin rue de Rivoli. \n \n De nombreuses boutiques sont encore ouvertes. Mais vous n'avez ni le temps, ni les moyens de vous acheter n'importe quoi ; il vous faut vous équiper pour la journée et vous n'avez que 10 euros. \n \n Vous vous dirigez vers la pharmacie la plus proche. \n \n Vous avez le choix entre plusieurs objets : \n 1- un masque FFP2 à 6 euros \n 2- du sérum physiologique pour toute la journée à 3 euros \n 3- des bandages à 3 euros \n 4- des lunnettes de protection à 4 euros \n 0- Sortir de la pharmacie.")
    choix :int=-1
    
    while choix!=0 :
        print (" Il vous reste ",gamestate["argent"], "euros.")
        choix=int(input("Que choisissez-vous ?"))
        if choix==1:
            if gamestate["argent"] >= 6:
                gamestate["inventaire"].append("masque")
                gamestate["argent"] -= 6
            else:
                print("Vous n'avez plus assez d'argent")
        elif choix==2:
            if gamestate["argent"] >= 3:
                gamestate["inventaire"].append("serum")
                gamestate["argent"] -= 3
            else:
                print("Vous n'avez plus assez d'argent")
        elif choix==3:
            if gamestate["argent"] >= 3:
                gamestate["inventaire"].append("bandages")
                gamestate["argent"] -= 3
            else:
                print("Vous n'avez plus assez d'argent")
        elif choix==4:
            if gamestate["argent"] >= 3:
                gamestate["inventaire"].append("lunettes")
                gamestate["argent"] -= 3
            else:
                print("Vous n'avez plus assez d'argent")
        else:
            print("Choix non prévu, veuillez utiliser un chiffre compris entre 0 et 4")
    print (" Il vous reste ",gamestate["argent"], "euros.")
    print ("Vous sortez de la pharmacie. Vous voilà fin prêt pour la manifestation qui s'annonce. Vous et vos amis vous rejoignez donc le cortège pour la suite de la manifestation.")
    res= 7
    return res
