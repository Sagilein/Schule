alter_erfragen = int(input("Wie alt sind Sie:"))


if alter_erfragen >= 60:
    print("Sie sind bereits in Pension. Über 60")


elif alter_erfragen >= 40:
    print("Sie sind am Peak Ihrer Karriere. Älter als 40")

elif alter_erfragen >= 20:
    print("Sie sind Jung. Sie arbeiten oder Studieren")


elif alter_erfragen >= 3 and alter_erfragen <= 19:
    print("Sie sind sehr jung. Wahrscheinlich gehen Sie zur Schule noch. Zwischen 3 und 18 ist meine Vermutung.")

else:
    print("Sie sind ein Baby.")