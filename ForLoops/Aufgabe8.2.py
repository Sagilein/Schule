
while True:
    for i in range(1,11,1):
        for j in range(1,11,1):
            print(f"{i} * {j} = {i*j}")

    fragen = input("Wollen Sie die Ausgabe wiederholen (y/n):").lower()
    if fragen == "n":
        print("Kein Problem. Schönen Tag noch")
        break
