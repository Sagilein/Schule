getraenkeliste = {}

while True:

    hinzufuegen= input("Brauchen wir ein Getränk:")
    anzahl = int(input(f"Wie viel {hinzufuegen}:"))

    if hinzufuegen in getraenkeliste.keys():
        getraenkeliste[hinzufuegen] += anzahl

    getraenkeliste.setdefault(hinzufuegen,anzahl)

    


    for i,k in getraenkeliste.items():
        print(f"{i}: {k}")