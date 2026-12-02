
zapfen_abfragen = int(input("Mit welcher zahl soll der Zapfen multipliziert werden):"))
inkrement = 2

for i in range(1,9):
    print(zapfen_abfragen)
    zapfen_abfragen *=inkrement
    inkrement +=1

inkrement =2
for j in range(1,10):
    print(int(zapfen_abfragen))
    zapfen_abfragen/=inkrement
    inkrement+=1