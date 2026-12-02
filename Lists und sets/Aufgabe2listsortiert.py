import random as rnd


zufallszahlen = list()
for i in range(30):
    zufallszahlen.append(rnd.randint(1,101))

zufallszahlen.sort()

for zahl in range(len(zufallszahlen)):
    print(zufallszahlen[zahl])

print()

zufallszahlen.reverse()

for zahl_reverse in range(len(zufallszahlen)):
    print(zufallszahlen[zahl_reverse])



