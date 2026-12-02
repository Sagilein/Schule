
class  Mietobjekt:

    def __init__(self, topnr, quadratmeter, miete_pro_quadatmeter ):
        self.topnr = topnr
        self.quadratmeter = quadratmeter
        self.miete_pro_quadratmeter = miete_pro_quadatmeter

    @property
    def topnr(self):
        return self._topnr

    @topnr.setter
    def topnr(self,value):
        self._topnr=value

    @property
    def quadratmeter(self):
        return self._quadratmeter
    
    @quadratmeter.setter 
    def quadratmeter(self,value):
        self._quadratmeter = value

    @property
    def miete_pro_quadratmeter(self):
        return self._miete_pro_quadratmeter 

    @miete_pro_quadratmeter.setter 
    def miete_pro_quadratmeter(self,value):
        self._miete_pro_quadratmeter = value



    def miete(self): #miete mit multi wieder zurückgeben
        return self.quadratmeter * self.miete_pro_quadratmeter


    def __str__(self):
        return f"der Nummer {self.topnr} ist {self.quadratmeter}m² groß. "


class Garconniere(Mietobjekt):

    def __init__(self,topnr, quadratmeter, miete_pro_quadatmeter ):
        super().__init__(topnr,quadratmeter, miete_pro_quadatmeter)

    def __str__(self):
        return f"Eine Garconniere mit {super().__str__()} Miete gesamt ist: {super().miete()}€."

class Wohnung(Mietobjekt):

    def __init__(self,topnr,quadratmeter, miete_pro_quadatmeter,anzahl_zimmer):
        super().__init__(topnr,quadratmeter, miete_pro_quadatmeter)
        self.anzahl_zimmer = anzahl_zimmer

    @property
    def anzahl_zimmer(self):
        return self._anzahl_zimmer

    @anzahl_zimmer.setter 
    def anzahl_zimmer(self,value):
        self._anzahl_zimmer = value


    def miete_wohnung(self):
        miete_gesamt =super().miete()+(10*self.anzahl_zimmer)
        return miete_gesamt

    def __str__(self):
        return f"Die Wohnung mit {super().__str__()} Miete gesamt ist: {self.miete_wohnung()}€. Anzahl der Zimmer: {self.anzahl_zimmer}."


wohnung1=Wohnung(6,65,12.5,3)
garconniere1 = Garconniere(2,35,9.00)

print(wohnung1)
print(f"Miete der Wohnung: {wohnung1.miete_wohnung()} Euro")

print()

print(garconniere1)
print(f"Miete der Garconniere: {garconniere1.miete()} Euro")