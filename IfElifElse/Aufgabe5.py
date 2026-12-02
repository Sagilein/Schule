artikelbezecihung =input("Wie heißt der Artikel:")

stueckpreis = float(input("Preis pro Stück bitte:"))

anzahl_bestellt = int(input("Anzahl die bestellt wurde:"))

if anzahl_bestellt < 10:
    rabatt = 0
    print("Sie bekommen keinen Rabatt. Erst ab 10 Stück.")

elif anzahl_bestellt >= 10 and anzahl_bestellt <= 99:
    print("Da Sie zwischen 10 und 99 Stück ebstellt haben, gibt es 5 % Rabatt")
    rabatt = 0.05

else:
    print("Da Sie über 100 Stück bestellt haben bekommen Sie 10% RAbatt.")
    rabatt = 0.1

gesamtpreis = stueckpreis * anzahl_bestellt
rabattierter_preis = gesamtpreis - (gesamtpreis*rabatt) 

print(f"Es wurden {artikelbezecihung} bestellt. Preis pro Stück: {stueckpreis:.2f} und ingesamt {anzahl_bestellt} Stück. Gesamtpreis ist dann: {gesamtpreis:.2f} und mit Rabatt {rabattierter_preis:.2f} Euro.")