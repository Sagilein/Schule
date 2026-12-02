while True:
    wohnort = input("Wo wohnen Sie:")

    if wohnort == "":
        print("Schönen Tag noch.")
        break
    
    if wohnort != "":
        print(f"Aha, Sie wohnen in {wohnort}")

    