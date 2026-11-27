def page3 (gamestate: dict) -> int :
    res: int = -2
    print("Vous suivez maintenant le cortège depuis deux heures. Beaucoup de monde vous ont rejoins depuis le début et des tensions commence à apparaître ; les crs arrivent.\n Le cortège arrive à la Place de la République quand soudain un policier tire une bombe lacrimogène vers vous. Si vous avez des lunettes de protection vous arrivez à vous en protéger partiellement.  \n  Votre gorge vous pique mais vos yeux sont protégés. Vous perdez tout de même 2 points de vie. \n Sinon, vous la subissez dans son intégralité ; vos yeux vous piquent et votre gorge vous brûle ; vous perdez 4 points de vie  ")
    if "lunettes de protection" in gamestate['inventaire']:       
        gamestate['vie'] -= 2
        print ("Il vous reste ",gamestate['vie']," points de vie.")
    else:
        gamestate['vie'] -= 4
        print ("Il vous reste ",gamestate['vie']," points de vie.")
        print("Cet incident vous a marqué et certains de vos amis sont inquiets pour la suite des événements. Il n'est pas trop tard pour changer d'avis ; vous pouvez encore aller à la place Vendome ou à la rue Rivolli. \n Que faites vous ? \n 1: Malgré cet incident vous décidez de rester et de continuer le cortège \n 2: Vous vous rendez à la place Vendôme \n 3: Direction la rue Rivoli")
        choix: int = 0
        while choix != 1 and choix != 2 and choix != 3:
              choix= int(input("Que faites-vous ?"))
              if choix == 1:
                  res=6
              elif choix  == 2:
                  res=4
              elif choix == 3:
                  res=5
              else :
                  print("Choix non valide : Contentez vous de donner le numéro de votre choix (1,2 ou3)")
    return res