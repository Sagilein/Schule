

while True:
    quersumme =0
    zahl = int(input("Von welcher Zahl wollen SIe die Quersumme haben: "))

    while zahl !=0:
        quersumme += zahl%10
        zahl //=10

    print(quersumme)

    fragen = input("Wollen Sie weitermachen?: Falls nein bitte 0 schreiben:")

    if fragen == "0":
        print("Kein Porblem schönene Tag noch.")
        break