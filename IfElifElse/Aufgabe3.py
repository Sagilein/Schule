erreichte_punkteanzahl = float(input("Wie viele Punkte haben Sie erreicht:"))

max_punkteanzahl = float(input("Wie viele Puntke konnte man erreichen:"))

prozente_erreicht = erreichte_punkteanzahl / max_punkteanzahl * 100



if prozente_erreicht >= 90:
    note = "sehr gut"

elif  prozente_erreicht >= 80:
    note = "gut"

elif prozente_erreicht >= 70:
    note = "befriedigend" 

elif  prozente_erreicht >= 60:
    note = "genügend"

elif prozente_erreicht <= 59:
    note = "nicht genügend"  


print(f"Sie haben {erreichte_punkteanzahl:.2f} Punkte erreicht von {max_punkteanzahl:.0f} möglichen Punkten. Das ist die Note {note}.")      
