def page5 (gamestate: dict) -> int :
    res: int = -2
    print("Vous voici enfin à la place Vendôme. \n \n De nombreuses boutiques sont encore ouvertes. Mais vous n'avez ni le temps, ni les moyens de vous acheter n'importe quoi ; il vous faut vous équiper pour la journée et vous n'avez que 10 euros. \n \n Vous vous dirigez vers la brocante ouverte pour la matinée. \n \n Vous avez le choix entre plusieurs objets : \n 1- une cagoule à 2 euros \n 2- des gants de protection à 3 euros \n 3- une fausse carte de presse à 10 euros \n 4- un casque à 6 euros \n 0- Sortir de la brocante.")
    choix :int=-1
    
    while choix!=0 :
        print (" Il vous reste ",gamestate["argent"], "euros.")
        choix=int(input("Que choisissez-vous ?"))
        if choix==1:
            if gamestate["argent"] >= 2:
                gamestate["inventaire"].append("cagoule")
                gamestate["argent"] -= 2
            else:
                print("Vous n'avez plus assez d'argent")
        elif choix==2:
            if gamestate["argent"] >= 3:
                gamestate["inventaire"].append("gants de protection")
                gamestate["argent"] -= 3
            else:
                print("Vous n'avez plus assez d'argent")
        elif choix==3:
            if gamestate["argent"] >= 10:
                gamestate["inventaire"].append("carte de presse")
                gamestate["argent"] -= 10
            else:
                print("Vous n'avez plus assez d'argent")
        elif choix==4:
            if gamestate["argent"] >= 6:
                gamestate["inventaire"].append("casque")
                gamestate["argent"] -= 6
            else:
                print("Vous n'avez plus assez d'argent")
        else:
            print("Choix non prévu, veuillez utiliser un chiffre compris entre 0 et 4")
    print (" Il vous reste ",gamestate["argent"], "euros.")
    print ("Vous sortez de la brocante. Vous voilà fin prêt pour la manifestation qui s'annonce. Vous et vos amis vous rejoignez donc le cortège pour la suite de la manifestation.")
    res= 7
    return res
