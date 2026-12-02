
import math as m



def umfang(a,b):
    return float(2*(a+b))


def flaeche(a,b):
    return float(a*b)

def diagonale(a,b):
    return m.sqrt(m.pow(a,2)+m.pow(b,2))




##########################
def quersumme_berechnen(zahl):
    quersumme = 0
    
    while zahl !=0:
        quersumme += zahl%10
        zahl //=10

    return quersumme


def ggtVariante1(zahl1,zahl2):

    while zahl1 != zahl2:
        if zahl1 < zahl2:
            zahl1, zahl2 = zahl2, zahl1
            zahl1 = zahl1 - zahl2
    

    return zahl1

def ggtVariante2(zahl1,zahl2):

    while zahl2 != 0:
        restwert=zahl1%zahl2 
        zahl1,zahl2 = zahl2, restwert
    

    return zahl1