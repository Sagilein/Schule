import math as m

while True:
    dezimalzahl_fuer_radius = float(input("Geben Sie den Radius des Kreises ein: "))
    if dezimalzahl_fuer_radius <0:
        print("Die Zahl MUSS positiv sein bitte!")
        continue
    break

durchmesser = 2*dezimalzahl_fuer_radius
umfang = 2*dezimalzahl_fuer_radius*m.pi
flaeche = (m.pow(dezimalzahl_fuer_radius,2)) *m.pi


print(f"Der Durchmesser ist {durchmesser:.3f} cm, der Umfang beträgt {umfang:.3f} cm und die Fläche {flaeche:.3f} cm.")