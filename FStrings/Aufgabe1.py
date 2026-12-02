menge=10
artikel_bezeichnung ="Schuhe"
preis_pro_stueck =13.56

menge2=20
artikel_bezeichnung2 ="Hosen"
preis_pro_stueck2 =113.57

menge3=4
artikel_bezeichnung3 ="Hemden"
preis_pro_stueck3 =75.86

menge4=300
artikel_bezeichnung4 ="Socken"
preis_pro_stueck4 =4.20

titel1 = "Menge"
titel2 = "Artikel"
titel3 = "Preis"
titel4 = "Gesamt"

print(f"{titel1:>8}{titel2:>8}{titel3:>12}{titel4:>9}")
print(f"{menge:8n} {artikel_bezeichnung:<10} {preis_pro_stueck:8.2f} {menge*preis_pro_stueck:8.2f}")
print(f"{menge2:8n} {artikel_bezeichnung2:<10} {preis_pro_stueck2:8.2f} {menge*preis_pro_stueck2:8.2f}")
print(f"{menge3:8n} {artikel_bezeichnung3:<10} {preis_pro_stueck3:8.2f} {menge*preis_pro_stueck3:8.2f}")
print(f"{menge4:8n} {artikel_bezeichnung4:<10} {preis_pro_stueck4:8.2f} {menge*preis_pro_stueck4:8.2f}")