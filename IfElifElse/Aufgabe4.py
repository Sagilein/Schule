
zahl1= int(input("Zahl1:"))
zahl2= int(input("Zahl2:"))

if zahl1%2 == 0 and zahl2%2 == 0:
    print(f"Zahl 1 ist gerade und Zahl 2 ist gerade.")

elif zahl1%2 == 0 and zahl2%2 != 0:
    print(f"Zahl 1 ist gerade und Zahl 2 ist ungerade.")

elif zahl1%2 != 0 and zahl2%2 == 0:
    print(f"Zahl 1 ist ungerade und Zahl 2 ist gerade.")

else:
    print("Wahrscheinlich sind beide Zahlen ungerade. Nicht Sinn der Sache")



print("Ich bin fertig")