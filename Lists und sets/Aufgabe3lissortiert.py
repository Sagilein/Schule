import random as rnd


zufallszahlen = list()
for i in range(30):
    zufallszahlen.append(rnd.randint(1,101))

for zahl in zufallszahlen:
    print(zahl)

print()

zufallszahlen.sort(key=lambda x:x, reverse=True)

for zahlen_lambda in zufallszahlen:
    print(zahlen_lambda)