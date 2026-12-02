import random as rnd

artikelliste = list()
artikelnummer = 0


while len(artikelliste) <9:
    artikelnummer +=1
    artikelliste.append(["Artikel"+str(artikelnummer),float(rnd.randint(1,100))])

for artikel in artikelliste:
    print(artikel)

print()

artikelliste.sort(key = lambda x:x[1])


for preis in artikelliste:
    print(preis)