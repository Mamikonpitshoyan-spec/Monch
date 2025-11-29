import msvcrt
import random
import os

a = int(input("enter a: "))
b = int(input("enter b: "))
monkeyI = random.randint(1, a - 2)
monkeyJ = random.randint(1, b - 2)
bananaI = random.randint(1, a - 2)
bananaJ = random.randint(1, b - 2)
очки = 0
while True:
    x = msvcrt.getwche().lower()
    if x == "a":
        monkeyJ -= 1
    elif x == "d":
        monkeyJ += 1
    elif x == "w":
        monkeyI -= 1
    elif x == "s":
        monkeyI += 1
    else:
        break
    if monkeyI <= 0:
        monkeyI = a - 2
    elif monkeyI >= a - 1:
        monkeyI = 1

    if monkeyJ <= 0:
        monkeyJ = b - 2
    elif monkeyJ >= b - 1:
        monkeyJ = 1
    os.system('cls')
    for i in range(0, a):
        for j in range(0, b):
            if j == 0 or j == b - 1:
                print("|", end=" ")
            elif i == 0 or i == a - 1:
                print("-", end=" ")
            elif i == monkeyI and j == monkeyJ:
                print("🐒", end="")
            elif i == bananaI and j == bananaJ :
                print("🍌", end="")
            elif  bananaI == monkeyI and bananaJ == monkeyJ:
                  очки += 1
                  while True:
                      
                    bananaI = random.randint(1 , a - 2)
                    bananaJ = random.randint(1 , b - 2)
                    if  bananaI != monkeyI or bananaJ != monkeyJ:
                        break
                    
            else:
                    print(".", end=" ")      
        print()
    print(f"\nочки։{очки}")  