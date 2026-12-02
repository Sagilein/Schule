class Elektrobass:

    __anzahl = 0

    @classmethod
    def anzahl_elektrobaesse(cls):
        return cls.__anzahl

    def __init__(self, marke, anzahl_saiten, hat_bundstege):
        self.marke = marke
        self.anzahl_saiten = anzahl_saiten
        self.hat_bundstege = hat_bundstege
        Elektrobass.__anzahl +=1

    def spielen(self):
        return f"Das Elektrobass der Marke {self.marke} spielt gerade."

    def bundsteg_ja_nein(self): 

        if self.hat_bundstege == "Ja":
            bundstege_haben = "Ja"

        else:
            bundstege_haben ="Nein"

        return bundstege_haben


    def __str__(self):
        return f" Das Elektrobass der Marke {self.marke} hat insgesamt {self.anzahl_saiten} Saiten und, ob sie eine Bundstege besitzt: '{self.bundsteg_ja_nein()}'."


elektrobass1 = Elektrobass("Squier", 4, "Ja" )
elektrobass2 = Elektrobass("Yamaha", 5, "Nein" )

print(elektrobass1)
print(elektrobass2)

print()

print(Elektrobass.spielen(elektrobass1))
print(Elektrobass.spielen(elektrobass2))

print()

print(f"Anzahl an Elektrobässe: {Elektrobass.anzahl_elektrobaesse()}")