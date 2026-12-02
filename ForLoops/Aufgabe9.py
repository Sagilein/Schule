
zahl1_von = int(input("Von welcher Zahl anfangen beim 1x1:"))
zahl1_bis = int(input("Bis zu welcher Zahl beim 1x1:"))

zahl2_von = int(input("Bei welchem Multiplikator anfangen beim 1x1:"))
zahl2_bis = int(input("Bei welchem Multiplikator enden beim 1x1:"))


for i in range(zahl1_von,zahl1_bis+1,1):
    for j in range(zahl1_von,zahl2_bis+1,1):
        print(f"{i} * {j} = {i*j}")