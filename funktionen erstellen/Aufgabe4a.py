from Funktionenerstellt import isPrimzahlAiGenerated
 
weiter = "j"
while weiter.lower() == "j":
    zahl = int(input("Bitte geben Sie eine ganze Zahl ein: "))
 
    if isPrimzahlAiGenerated(zahl):
        print(zahl, "ist eine Primzahl.")
    else:
        print(zahl, "ist keine Primzahl.")
 
    weiter = input("Möchten Sie eine weitere Zahl eingeben? (j/n): ")
 
print("Programm beendet.")