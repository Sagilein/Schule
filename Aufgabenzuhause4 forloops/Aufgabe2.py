
while True:

    startwert = int(input("Bei welcher Zahl sollen wir starten:"))
    endwert = int(input("Bei welcher Zahl sollen wir ende:"))

    if startwert > endwert:
            print("Der Startwert kann nicht größer sein, aks der endwert!!!")
            continue

    
    schrittweise=input("In welcher Schrittweise sollen wir vorangehen?")


    if schrittweise == "":
        schrittweise =1

    else:
        schrittweise = int(schrittweise)
        

        
    if schrittweise <=0:
            print("Die Schrittweise muss größer als 1 sein!")
            continue


    print(f"Startwert: {startwert}")
    print(f"Endwert: {endwert}")
    print(f"Schrittweise: {schrittweise}")


    for i in range(startwert,endwert+1,schrittweise):
        print(i)