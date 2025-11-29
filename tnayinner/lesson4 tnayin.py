# 1
# a = int(input("a =  "))
# b = int(input("b =  "))
# if a>b:
#     max=a
# else:
#     max=b    
# print(max)







# 2
# a = int(input("a=  "))
# b = int(input("b=  "))
# c = int(input("c=  "))
# oldest = max(a , b , c)
# yongest = min(a , b , c)
# print("Oldest",oldest)
# print("Yongest",yongest)   







# 3
# a = (int(input("Input ")))
# b = int(str(a)[::-1])
# print("Output",b)





# 4

# Harc1 = input("Are you ready?  ")

# if Harc1 == "Yes":
#     x = int(input("How old are you?   "))
#     Harc2 = input("Enter your gender   ")
#     if Harc2 == "F":
#         print("You can only work in urban jobs")
#     else:
#         if x>=20 and x<=40:
#             print("You can work anywher")
#         else:
#             print("Error")
# else:
#     print("Try again")            







# 5
# import random
# name = input("Enter your name  ")
# start = input(f"Hello {name} are you ready?")
# if start == "Yes":
#     print("Start raund")
#     choises = ["Rock","Paper","Scissors"]
#     while True:

#         PC = random.choices(choises)
#         name = input('Enter yourre choice("Rock","Paper","Scissors"): ')

#         if PC == name:
#          print("0:0")
#          continue
         
#         elif PC == "Rock" and name == "Scissors" or PC == "Paper" and name == "Rock" or PC == "Scissors" and name == "Paper":
#             print("PC  win this match","Pc 1:0 ",name)
#             break
#         else :
#             print("PC LOOSE this match""Pc 0:1 ",)
#             break

# else:
#     print("Try again")









# 6
# import random
# name = input("Enter your name  ")
# while True:
#     a = int(input("a=  "))
#     pc = random.randint(0,10**9)
#     if (a/pc)*100>20:
#         Print(name,"You are bloger")
#     else:
#         print("Pc are bloger")    




# 7
# DISTANCE = 12
# Pc_time = 3
# My_time = Pc_time*1.1
# My_speed = DISTANCE/(My_time/60) 
# print("Your speed = ",My_speed)