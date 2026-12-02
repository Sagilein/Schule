
zahl1= input("Zahl1:")
zahl2= input("Zahl2:")

rechenoperation= input("WElche REchenoperation (add/sub/mult/div)):")

if zahl1 == "" or zahl2 == "":
    print("Sie müssen eine Zahl eingeben")
    exit()

zahl1= float(zahl1)
zahl2= float(zahl2)

if rechenoperation == "add":
    print(f"Zahl1 {zahl1} und Zahl 2 {zahl2} ergibt addiert {zahl1 + zahl2}")

elif rechenoperation == "sub":
    print(f"Zahl1 {zahl1} und Zahl 2 {zahl2} ergibt subtrahiert {zahl1 - zahl2}")

elif rechenoperation == "mult":
    print(f"Zahl1 {zahl1} und Zahl 2 {zahl2} ergibt multipliziert {zahl1 * zahl2}")

elif rechenoperation == "div":
    print(f"Zahl1 {zahl1} und Zahl 2 {zahl2} ergibt dividiert {zahl1 / zahl2}")


else:
    print("Nein, bitte. Die Eingabe bei Rechenoepration muss: add/sub/mult/div sein!!!")

