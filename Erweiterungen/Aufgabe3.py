import random as rnd


while True:
    random_zahl_von = int(input("Von wo sollen wir die Zahl randomisieren?:"))
    random_zahl_bis = int(input("Bis wohin sollen wir die Zahlen randomisieren?:"))
    if random_zahl_bis<random_zahl_von:
        print("Sie müssen eine untergrenze angeben, die kleiner ist, als die der obergrenze oder gleich")
        continue
    break



print(f"Random Zahl ist: {rnd.randint(random_zahl_von,random_zahl_bis)}")