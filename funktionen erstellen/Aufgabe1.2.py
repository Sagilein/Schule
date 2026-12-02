benutzer = "Sagi"

def benutzer_wechseln(neuerbenutzer):
    global benutzer
    benutzer = neuerbenutzer
    

print("Aktueller Benutzer " + benutzer)

benutzer_wechseln("Hildegard")

print("Aktueller Benutzer " + benutzer)