schueler = {}


while True:

    matrikelnummer = input("Wie lautet die Matrikelnummer des Schülers:")

    vorname= input("Vorname:")
    nachname= input("Nachname:")
    alter= int(input("Alter:"))

    schueler.setdefault(matrikelnummer, {
        
        "vorname": vorname,
        
        "nachname":nachname,
        
        "alter" : alter
        
        })
    
    for nummer,daten in schueler.items():

        print(f"""

        Matrikelnummer: {nummer}
        Vorname: {daten['vorname']}
        Nachname: {daten['nachname']}
        Alter: {daten['alter']}

        Gesamtalter aller Personen: {sum(daten['alter'] for daten in schueler.values())}



        """)
    


