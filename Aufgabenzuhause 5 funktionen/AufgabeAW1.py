import funktionen as f



while True:

    rechteck_a = int(input("Wie lang soll die a Seite haben des Rechstecks:"))
    if rechteck_a <0:
        print("Sie müssen eine positive Zahl eingeben.")
        continue
    rechteck_b = int(input("Wie lang soll die b Seite haben des Rechstecks:"))
    if rechteck_b <0:
            print("Sie müssen eine positive Zahl eingeben.")
            continue


    print(f"Der Umfang des Rechtecks beträgt {f.umfang(rechteck_a,rechteck_b):.2f}cm.")
    print(f"Die Fläche des Rechtecks beträgt {f.flaeche(rechteck_a,rechteck_b):.2f}cm.")
    print(f"Die Diagonale des Rechtecks beträgt {f.diagonale(rechteck_a,rechteck_b):.2f}cm.")

    fragen_erneut = input("Wollen Sie ein ein weiteres REchteck eingeben (y/n?").lower()

    if fragen_erneut == "n":
        print("Kein Problem")
        break



