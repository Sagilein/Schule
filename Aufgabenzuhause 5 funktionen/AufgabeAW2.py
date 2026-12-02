import funktionen as f 


while True:
    untergrenze = int(input("Wo sollen wir beginnen bzw wo sit die UNtergrenze:"))
    
    obergrenze = int(input("Wo sollen wir ende bzw wo sit die Obergrenze:"))

    if untergrenze == obergrenze:
        print("Die Untergrenze muss kleienr als die Obergrenze sein.")
        continue

    for i in range(untergrenze,obergrenze+1,1):
        print(f"Die Quersumme der Zahl {i} beträgt {f.quersumme_berechnen(i)}")

    fragen = input("WOllen Sie weitet machen:").lower()

    if fragen=="n":
        print("KeinProblem")
        break