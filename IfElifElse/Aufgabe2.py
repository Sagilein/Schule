
alter_abfragen = int(input("Wie alt sind Sie:"))
alter = alter_abfragen

if alter < 12:
    print(f"Das Ticket kostet für Sie 5 Euro")

elif alter >= 12 and alter < 17:
    print(f"Das Ticket kostet für Sie 8 Euro")

elif alter >= 17 and alter < 65:
    print(f"Das Ticket kostet für Sie 12 Euro")

elif alter >= 65:
    print(f"Das Ticket kostet für Sie 6 Euro")

wochentag = input("WElchen Wochentag haeben wir heute:").lower()

if wochentag == "donnerstag":
    print("Oh das trifft sich ja gut. Sie erhalten 2 Euro Rabatt auf Ihr Ticket.")

elif wochentag == "dienstag":
    print("Oh das trifft sich ja gut. Sie erhalten 2 Euro Rabatt auf Ihr Ticket.")

else:
    print("Schönen Tag noch, Donnerstag udn Dienstags gibt es Rabatte")    