"""Rechnungsarten!"""
import math

def addieren(a,b):
    """return von Addition zahla und zahlb"""
    return a+b

def subtraktion(a,b):
    """return von Subtraktion zahla und zahlb"""
    return a-b

def multiplikation(a,b):
    """return von Addition zahla und zahlb"""
    return a*b

def division(a,b):
    """return von Addition zahla und zahlb"""
    return a/b

def isPrimzahl(zahl):
    istPrim=True

    if zahl <= 1:
        istPrim = False
        print(f"Die Zahl {zahl} ist eine Primzahl: {istPrim}")
        return False

    if zahl ==2:
        istPrim=True
        print(f"Die Zahl {zahl} ist eine Primzahl: {istPrim}")
        return True
    
    if zahl %2==0:
        istPrim = False
        print(f"Die Zahl {zahl} ist eine Primzahl: {istPrim}")
        return False

    for i in range(3, zahl//2,2 ):
            if zahl % i == 0:
                istPrim=False
                break

    print(f"Die Zahl {zahl} ist eine Primzahl: {istPrim}")

    return istPrim

def isPrimzahlAiGenerated(zahl):
    """Aufgabe 3a: KI-generierte Variante (Probedivision bis zur Wurzel)."""
    if zahl < 2:
        return False
    if zahl == 2:
        return True
    if zahl % 2 == 0:
        return False
    for teiler in range(3, math.isqrt(zahl) + 1, 2):   # nur ungerade Teiler bis √zahl
        if zahl % teiler == 0:
            return False
    return True
    
    

  




   
     

#def main():
    #print(f"Addition der 2 Zahlen: {addieren(5,3)}.")
    #print(f"Subtraktion der 2 Zahlen: {subtraktion(5,3)}.")
    #print(f"Multiplikationder 2 Zahlen: {multiplikation(5,3)}.")
    #print(f"Division der 2 Zahlen: {division(5,3):.2f}.")

#if __name__ == "__main__":
    #main()