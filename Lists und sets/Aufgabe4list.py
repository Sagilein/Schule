lieblingsgerichte = [ ["Burger", 12.90],
                      ["Pizza",9.90], 
                      ["Döner", 4.50], 
                      ["Currywurst", 8.50], 
                      ["Leberkäse", 3.50]]


while True:

    bestellungsnummer = int(input("Was wollen Sie bestellen (1-5):"))
    if bestellungsnummer >5 or bestellungsnummer <= 0:
        print("Sie müssen eine Zahl zwischen 1 und 5 eingeben!")
        continue

    anzahl = int(input("Wie oft wollen Sie das Gericht bestellen?"))

    if  bestellungsnummer <= 0:
        print("Sie müssen eine positiven Zahl eingeben eingeben!")
        continue
    
    print(f"Perfekt. Sie haben die Nummer {bestellungsnummer} bestellt. Gleich kommt ihre {anzahl} {lieblingsgerichte[bestellungsnummer-1][0]} mit dem Preis von {lieblingsgerichte[bestellungsnummer-1][1]*anzahl:.2f}.")
  

