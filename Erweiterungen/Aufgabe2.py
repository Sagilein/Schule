import random as rnd

random_zahl_von = int(input("Von wo sollen wir die Zahl randomisieren?:"))
random_zahl_bis = int(input("Bis wohin sollen wir die Zahlen randomisieren?:"))

for i in range(1):
    print(f"Random Zahl ist: {rnd.randint(random_zahl_von,random_zahl_bis)}")
    
