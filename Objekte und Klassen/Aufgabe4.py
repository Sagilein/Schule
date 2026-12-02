

class Buchbase:

    __lesedauer = 0
    __anzahl = 0

    def __init__(self,titel, autor):
        self.titel = titel
        self.autor = autor

    def __str__(self):
        return f"Das Buch {self.titel} stammt von {self.autor}."

    @property
    def titel(self):
        return self._titel 

    @titel.setter
    def titel(self,value):
        self._titel = value

    @property
    def autor(self):
        return self._autor
    
    @autor.setter 
    def autor(self,value):
        self._autor=value

    @classmethod
    def lesedauer_gesamt(cls):
        return cls.__lesedauer


    @classmethod
    def anzahl_gesamt(cls):
        return cls.__anzahl

class Buecher(Buchbase):

    def __init__(self,titel,autor,seitenanzahl ):
        super().__init__(titel,autor)
        self.seitenanzahl= seitenanzahl
       

    @property
    def seitenanzahl(self):
        return self._seitenanzahl

    @seitenanzahl.setter
    def seitenanzahl(self,value):
        self._seitenanzahl = value

    def lesen(self):
        return f"Das Buch {self.titel} hat {self.seitenanzahl} Seiten."

    def __str__(self):
        Buchbase._Buchbase__anzahl +=1
        Buchbase._Buchbase__lesedauer += self.seitenanzahl*2
        return f"{super().__str__()} Es hat {self.seitenanzahl} Seiten.)"

class Hoerbuecher(Buchbase):

    def __init__(self, titel, autor, dauer_in_minuten):
        super().__init__(titel,autor)
        self.dauer_in_minuten= dauer_in_minuten

    @property
    def dauer_in_minuten(self):
        return self._dauer_in_minuten

    @dauer_in_minuten.setter
    def dauer_in_minuten(self,value):
        self._dauer_in_minuten =value

    def vorlesen(self):
        return f"Das Vorlesen von {self.titel} dauert {self.dauer_in_minuten} Minuten."

    def __str__(self):
        Buchbase._Buchbase__anzahl +=1
        Buchbase._Buchbase__lesedauer += self.dauer_in_minuten
        return f"{super().__str__()} Es hat eine Vorlesedauer von {self.dauer_in_minuten} Minuten."


buch1 = Buecher("Harry Potter", "J.K Rowling", 500)
buch2 = Buecher("Die Welle", "Welleschütz", 250)

hoerbuch1 = Hoerbuecher("Die Maggots", "Greiter", 60)
hoerbuch2 = Hoerbuecher("Die Ritter", "Meister", 45)


print(buch1)
print(buch2)
print(hoerbuch1)
print(hoerbuch2)

print()

print(hoerbuch1.vorlesen())
print(hoerbuch2.vorlesen())

print(buch1.lesen())
print(buch2.lesen())

print(f"Gesamtlesedauer: {Buchbase.lesedauer_gesamt()}")
print(f"Gesamtanzahl an Objekten: {Buchbase.anzahl_gesamt()}")