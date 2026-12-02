import random as rn

zahlen = set()

while len(zahlen) < 11:
    zahlen.add(rn.randint(1,40))

print(zahlen)

#for i in range(10):
    #zahlen.add(rn.randint(1,40))

if 10 in zahlen:
    print("10 ist vorhanden")

else:
    print("10 ist nicht vorhanden")

#summe
print(f"Summe: {sum(zahlen)}")

#mittelwert
print(f"Mittelwert: {sum(zahlen)/len(zahlen):.2f}")

#minimum
print(f"Minimum: {min(zahlen)}")

#max
print(f"Maximum: {max(zahlen)}")

#sortiert
print(f"Sortiert: {sorted(zahlen)}")