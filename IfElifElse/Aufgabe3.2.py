geschlecht = input("Welches Geschlecht haben Sie (m/w):").lower()

alter = int(input("Wie alt sind Sie:"))

if geschlecht == "m" and alter <=64:
    print(f"Sie erreichen das Pensionsalter in {65-alter} Jahren")

elif geschlecht == "w" and alter <= 59:
    print(f"Sie erreichen das Pensionsalter in {60-alter} Jahren")

elif (geschlecht == "w" and 60-alter == 0) or  (geschlecht == "w" and 60-alter <0):
    print(f"Sie sind bereits in Pension. Glückwunsch und das bereits seit {alter-60} Jahren. Frau")

elif geschlecht == "m" and 65-alter == 0 or 65-alter <0:
    print(f"Sie sind bereits in Pension. Glückwunsch und das bereits seit {alter-65} Jahren. Mann")