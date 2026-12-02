import random as rnd


zufallszahlen = list(range(1,46,1))

lottozahlen = list()
zusatzzahl = list()

while len(lottozahlen)<6 and zusatzzahl == []:

    lottozahlen.append(rnd.choice(zufallszahlen))

    if lottozahlen[-1] in lottozahlen[:-1]:
        del lottozahlen[-1]


    if zusatzzahl == []:
        zusatzzahl.append(rnd.choice(zufallszahlen))


print(f"Lottozahlen: {lottozahlen}")
print(f"Zusatzzahl: {zusatzzahl}")