import random as rnd


zaehler = 1


for i in range(10):
    print(f"Random Zahl {zaehler}: {rnd.randint(-100,100):>5}")
    zaehler +=1
