zeilenwunsch_verschachtelt = int(input("Wie viele Zeilen wollen Sie haben?"))
zeilenwunsch_nicht_verschachtelt= int(input("Wie viele Zeilen wollen Sie haben bei den nciht verschachtelten?"))

wunsch_anzahl_verschachtelt = int(input("Wie viel Stück der verschachtelten wollen Sie haben:"))
wunsch_anzahl_nicht_verschachtelt = int(input("Wie viel Stück der nicht verschachtelten wollen Sie haben:"))

print("Verschachtelt!")
zeile =""
for i in range(wunsch_anzahl_verschachtelt):
    zeile =""
    for j in range(1,zeilenwunsch_verschachtelt+1,1):
        zeile+= "* "
        print(zeile)    



print("Nicht verschachtelt.")

zeile = ""

for i in range(1,zeilenwunsch_nicht_verschachtelt+1):
    zeile += "* "*i +"\n"
print(zeile*wunsch_anzahl_nicht_verschachtelt)
    