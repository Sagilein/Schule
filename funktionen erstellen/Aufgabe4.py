import Funktionenerstellt as fe 



while True:
    fragen_zahl = int(input("Welceh Zahl wollen SIe testen, ob es eine Primzahl ist:"))

    fe.isPrimzahl(fragen_zahl)

    fragen_wiederholen = input("Wollen Sie weiter fragen stellen (y/n):").lower()

    if fragen_wiederholen == "n":
        print("Kein Problem. SChönen Tag")
        break