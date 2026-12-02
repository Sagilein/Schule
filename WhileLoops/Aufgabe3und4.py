
quersumme =0

zahl = int(input("Von welcher Zahl wollen SIe die Quersumme haben:? "))

while zahl !=0:
    quersumme += zahl%10
    zahl //=10

print(quersumme)