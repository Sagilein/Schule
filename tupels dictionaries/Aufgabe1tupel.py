grenzen = (10000,20000,30000)
steuersaetze = (0,0.1,0.2,0.3)

jahreseinkommen = int(input("Wie viel verdienen Sie: "))

if jahreseinkommen < grenzen[0]:
    print(f"Sie zahlen {jahreseinkommen*steuersaetze[0]} Euro Steuer. Das sind {steuersaetze[0]:.2%}")

elif jahreseinkommen >= grenzen[0] and jahreseinkommen < grenzen [1]:
    print(f"Sie zahlen {jahreseinkommen*steuersaetze[1]} Euro Steuer. Das sind {steuersaetze[1]:.2%}")

elif jahreseinkommen >= grenzen[1] and jahreseinkommen < grenzen [2]:
    print(f"Sie zahlen {jahreseinkommen*steuersaetze[2]} Euro Steuer. Das sind {steuersaetze[2]:.2%}")

elif jahreseinkommen >= grenzen[2]:
    print(f"Sie zahlen {jahreseinkommen*steuersaetze[3]} Euro Steuer. Das sind {steuersaetze[3]:.2%}")

