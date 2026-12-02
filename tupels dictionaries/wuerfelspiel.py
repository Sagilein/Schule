import random as rnd 


versuche = 0

wuerfelspiel = list()

while True:
    
    for i in range(5):
        wuerfelspiel.append(rnd.randint(1,6))

    print(f"Die gewürftelten Zahlen sind:  {str(wuerfelspiel)}")


    while True:
        fragen= input("Sind sie zufrieden damit, oder wollen Sie eine Würfel entfernen und neu würfeln (y/n)?").lower()

        if fragen == "y":
            print(f"Perfekt. In {wuerfelspiel} dürften jetzt keine Duplikate mehr geben.\n")

            gelogen = 0
            for e in range(1):
                if len(wuerfelspiel) != len(set(wuerfelspiel)):
                    gelogen +=1

            if gelogen == 1:
                print("Sie haben gelogen es gibt Dupliakte!!!!!")
                versuche = 3
                break

            if len(wuerfelspiel) == len(set(wuerfelspiel)):
                break
        
        if fragen == "n":
            versuche +=1
            print((f""" 
                Welche Würfel wollen SIe entfernen?
                Drücken Sie eine Zahl zwischen 1-5:
                Gegeben sind:
        
            """))
            for i in range(len(wuerfelspiel)):
                print(f" Würfel {i+1} = {wuerfelspiel[i]}\n")

            auswahl_entfernen= int(input("Sie wollen was entfernen:"))

            del wuerfelspiel[auswahl_entfernen-1]
            wuerfelspiel.append(rnd.randint(1,6))
            print(f"Liste neu: \n")
            print(wuerfelspiel)


        if versuche == 3:
            break

    if len(wuerfelspiel) == len(set(wuerfelspiel)):
        print(f"Sie haben es geschafft. In {wuerfelspiel} sind keine Duplikate und sie haben nicht alle 3 Versuceh gebraucht")
        break
        
    if versuche == 3 or versuche >3:
        print("Sie haben verloren, da Sie 3 versuche gebraucht haben oder gelogen haben.")
        break
