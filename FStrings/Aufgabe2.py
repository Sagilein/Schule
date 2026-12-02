weiblich=int(input("Anzahl der weiblcihen Personen:"))
maennlich=int(input("Anzahl der maennlichen Personen:"))
divers=int(input("Anzahl der diversen Personen:"))

gesamt_personen = weiblich+maennlich+divers

print(f"Anzahl männlich: {maennlich:2n}\nAnzahl weiblich: {weiblich:2n}\nANzahl divers: {divers:2n}\nAnteil männlich: {maennlich/gesamt_personen:4.2%}\nAnteil weiblich: {weiblich/gesamt_personen:4.2%}\nAnteil divers: {divers/gesamt_personen:4.2%}\n")