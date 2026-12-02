vorname =input("Vorname bitte:")
nachname=input("Nachname bitte:")
alter=int(input("Wie alt sind Sie:"))
wohnort=input("Wo wohnen Sie:")
plz=input("Postleitzahl bitte eigeben:")


print("Sie wohnen in", wohnort, sep =":")
print("Ihr Vorname:", vorname + " und ihr Nachname" + " Perfekt weiter nun", sep =":", end="!\n")
print("Sesshaft in der Stadt", wohnort, "mit der Postleitzahl", plz, end=". Weiter geht es nun!\n" )
print("Ihr ganzes Profil", "Vorname",  vorname+ "\nNachname", nachname+ "\nAlter", str(alter)+ "\nWohnort", wohnort+ "\nPostleitzahl", plz, sep=": ", end="!\n" )
print("GEmma nachhause du", alter, "jähriger Sack\n")
