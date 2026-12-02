lieblingsgerichte = [ "Burger", "Pizza", "Döner", "Currywurst", "Leberkäse"]


while True:

    bestellungsnummer = int(input("Was wollen Sie bestellen (1-5):"))
    if bestellungsnummer >5 or bestellungsnummer <= 0:
        print("Sie müssen eine Zahl zwischen 1 und 5 eingeben!")
        continue

    print(f"Perfekt. Sie haben die Nummer {bestellungsnummer} bestellt. Gleich kommt ihr {lieblingsgerichte[bestellungsnummer-1]}.")
    break



