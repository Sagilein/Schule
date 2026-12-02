lieblingsgerichte = [ ["Burger", 12.90],
                      ["Pizza",9.90], 
                      ["Döner", 4.50], 
                      ["Currywurst", 8.50], 
                      ["Leberkäse", 3.50]]

#eingabe_speiße = input("Welche Speiße wollen Sie Ihrer Liste hinzufügen?")
#eingabe_preis =float(input("Bitte geben Sie den Preis für die Speiße dazu:"))
#lieblingsgerichte.append([eingabe_speiße, eingabe_preis])

#neueingabe = [[eingabe_speiße, eingabe_preis]]
#lieblingsgerichte= lieblingsgerichte + neueingabe

print(lieblingsgerichte)


while True:

    fragen = input("Wollen Sie vorwarts gehen 'v', rückwärts 'r' oder aufhören 'e': ")

    if fragen == "v":

        lieblingsgerichte = lieblingsgerichte + [lieblingsgerichte[0]]
        del lieblingsgerichte[0]
        print(lieblingsgerichte)

    elif fragen == "r":
        lieblingsgerichte = [lieblingsgerichte[-1]] + lieblingsgerichte
        del lieblingsgerichte[-1]
        print(lieblingsgerichte)

    else:
        print("Kein Problem. Schönen Tag")
        break


