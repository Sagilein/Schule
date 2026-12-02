while True:

    plz_erfragen = input("Welche PLZ haben SIe:")

    if plz_erfragen == "":
        break

    wohnort_erfragen = input("Wo wohnen SIe dann:").lower()

    if wohnort_erfragen =="":
        break

    if plz_erfragen == "7400" and wohnort_erfragen == "oberwart":
        print("Schöner Ort, ja kenne ich.")
        break

    print(f"Sie wohnen also in {wohnort_erfragen} und die Stadt hat die PLZ {plz_erfragen}.")

    
    