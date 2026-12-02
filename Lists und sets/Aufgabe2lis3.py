import random as rnd


zufallszahlen = list(range(1,46,1))
rnd.shuffle(zufallszahlen)
print(zufallszahlen)
lottozahlen = list()
zusatzzahl = list()


lottozahlen.append(zufallszahlen[rnd.randint(0,44)])

while lottozahlen[-1]  in lottozahlen[:-1]: #schwachsinn die zeile dauerloop haha
        del lottozahlen[-1]
        lottozahlen.append(zufallszahlen[rnd.randint(0,44)])

if not zusatzzahl: #oder mit if zufallszahl == []:
    zusatzzahl.append(zufallszahlen[34])


print(f"Lottozahlen: {lottozahlen}")
print(f"Zusatzzahl: {zusatzzahl}")

#viel getestet mit dem code
