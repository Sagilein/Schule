for i in range(5,-6,-1):
    print(i)

    if i == 0:
        fragen = input("Wollen Sie weitermachen, da ansonsten jetzt ins minus geprinted (y/n):").lower()

        if fragen == "n":
            print("Kein Problem")
            break