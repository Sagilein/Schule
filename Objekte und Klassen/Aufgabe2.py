

class Buch:
    __anzahl = 0
    __lesedauer = 0


    def __init__(self, titel, autor, seitenanzahl, beliebtheit):
        self.titel = titel
        self.autor = autor
        self.seitenanzahl = seitenanzahl
        self.beliebtheit = beliebtheit


        Buch.__anzahl +=1

        
    @classmethod
    def anzahl_gesamt(cls):
        return cls.__anzahl

    @classmethod
    def lesedauer_gesamt(cls):
        return cls.__lesedauer

    def lesen(self):
        Buch.__lesedauer += self.seitenanzahl * 2 
        return f"Buch {self.titel} vom Autor {self.autor} wird gerade gelesen."



    def __str__(self):
        
        return f"Das Buch {self.titel} vom Autor {self.autor} hat {self.seitenanzahl} Seiten und eine Beliebtheit von {self.beliebtheit}. "

buch1 = Buch("Harry Potter", "J.K Rowling", 500, 10/10)
buch2 = Buch("Die Welle", "Welleschütz", 250, 7/10)
buch3 = Buch("Die Indiander", "Gebrüder Grimm", 100, 4/10)
buch4 = Buch("Die Maurer", "Jones Indi", 50, 1/10)

buecher = [buch1,buch2,buch3,buch4]


buecher.sort(key=lambda x:x.seitenanzahl, reverse = True)

for buch in buecher:
    print(buch)

print()

buecher.sort(key=lambda x:len(x.titel))
for buch in buecher:
    print(Buch.lesen(buch))