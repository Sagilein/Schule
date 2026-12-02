name_roboter = input("Name Roboter:")
baujahr = int(input("Baujahr ROboter:"))
gewicht_in_kg = float(input("Gewicht Roboter:"))
aktuelles_jahr = int(input("Aktuelles Jahr:"))

print("Mein Name ist " + str(name_roboter) + " und wurde im Jahr " + str(baujahr) + " hergestellt.")

aktuelles_alter = aktuelles_jahr - baujahr

print("Der Roboter ist " + str(aktuelles_alter) + " Jahre alt.")
