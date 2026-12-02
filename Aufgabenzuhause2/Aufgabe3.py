menge = int(input("Wie viele Tassen Kaffee wollen Sie bestellen:"))
preis =float(input("Wie viel darf eine TAsse kosten:"))

gesamtpreis = menge * preis

print(f"""

    Sie haben {menge} Tassen KAffee bestellt.
    Der Preis pro TAsse beträgt {preis:.2f} Euro.
    Gesamtpreis: {gesamtpreis:.2f} Euro.

    """
)