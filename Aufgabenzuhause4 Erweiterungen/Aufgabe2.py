import random as rnd 




while True:

    versuche =0
    zufallszahl = rnd.randint(1,100)

    while True:
        zahl_erraten= int(input("Geben Sie eine Zahl ein, bei der Sie glauben, dass sie zwischen 1 und 100 ist:"))

        if versuche == 8:
            print("Das ist ihr letzter Versuch!!.")

        else:
            print(f"Das war Ihr {versuche+1} Versuch von 8.")


        if zahl_erraten == zufallszahl:
            print(f"Toll, sie haben die richtige Zahl erraten. Es war die Zahl {zufallszahl}.")
            break

        elif zahl_erraten <zufallszahl:
            print("Ihre erratene Zahl ist kleiner, als die Zufallszahl.")
            versuche +=1

        elif zahl_erraten >zufallszahl:
            print("Ihre erratene Zahl ist größer, als die Zufallszahl.")
            versuche +=1

        if versuche == 8:
            print(f"Sie haben verloren. Alle 8 VErsuche haben sie aufgebraucht und die Zahl nicht erraten. Die Zufallszahl war {zufallszahl}.")
            break

    fragen = input("Wollen SIe nochmals spielen (y/n):").lower()
    if fragen == "n":
        print("Kein Problem. Schönen Tag noch.")
        break
