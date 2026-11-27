def page2 (gamestate: dict) -> int :
    res: int = -2
    print("Vous rejoignez le cortège des manifestants.\n Pour l'instant, il n'y a pas grand monde ; il est tôt et vous êtes les permiers à défilés. \n Ennuyés, vos amis vous proposent de partir faire quelques emplettes pour être mieux préparés à la suite de la journée. Ils vous laissent le choix de la direction, que faites vous ? \n 1: Malgré le peu de monde, vous êtes galvanisés par la manifestation et vous décidez de rester. \n 2: Vous décidez de trouver de quoi vous nourrir pour la journée et de vous soignez en cas d'éventuelles blessures direction rue de Rivoli. \n 3: Mieux vaut prévenir que guérrir, vous décidez de trouver de quoi vous protéger à la place Vendôme ")
    while res != 3 and res != 4 and res!=5 :
        res=int(input("Où aller, 1,2 ou 3 ?"))+2
        if res != 3 and res != 4 and res!=5 :
            print(" Choix non valide, mets simplement le numéro de ton choix (1,2 ou 3)")
    return res
