import random as rnd


zufallszahlen = list(range(1,46,1))

lottozahlen = list()
zusatzzahl = list()

while len(lottozahlen)<6:

    lottozahlen.append(rnd.choice(zufallszahlen))

    if lottozahlen[-1] in lottozahlen[:-1]:
        del lottozahlen[-1]


    if not zusatzzahl: #oder mit if zufallszahl == []:
        zusatzzahl.append(rnd.choice(zufallszahlen))


print(f"Lottozahlen: {sorted(lottozahlen)}")
print(f"Zusatzzahl: {zusatzzahl}")