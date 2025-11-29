# 2-6, 13, 32, 34

# total = float(input('Enter total bill: '))
# service = total * 18 / 100
# tax = total * 21 / 100
# print(f'{total}(total)\n{service}(service)\n{tax}(tax)\n-->{total - service - tax}<--')


# price = int(input('Enter price: '))
# count_200 = price // 200
# price %= 200
# count_100 = price // 100
# price %= 100
# count_25 = price // 25
# price %= 25
# count_10 = price // 10
# price %= 10
# count_5 = price // 5
# price %= 5
# count_1 = price // 1
# price %= 1
# print(f'200({count_200})\n100({count_100})\n25({count_25})\n10({count_10})\n5({count_5})\n1({count_1})')


# number = 7485
# number = str(number)
# print(int(number[0]) + int(number[1]) + int(number[2]) + int(number[3]))


# number = int(input('Enter nnumber in range 1000 - 9999: '))
# print(number % 10 + number // 10 % 10 + number // 100 % 10 + number // 1000)


# -----------------------------------------------------------------------
# import math


# r = 500
# print(3.14 * r ** 2)
# print(math.pi * r ** 2)

# print(math.pi)
# -----------------------------------------------------------------------

# import մաթեմ

# print(մաթեմ.պի)
# ------------------------------------------
# import math


# x = 4.01
# print(round(x))
# print(math.ceil(x))


# x = 1.987451
# print(round(x))
# print(math.floor(x))
# ------------------------------------------
# import math

# print(math.pi)
# ------------------------------------------
# import math

# print(math.pi)


# from math import *

# print(pi)


# from math import pi, sqrt, floor

# print(pi)
# print(sqrt(64))


# import math as m

# print(m.pi)


# import matplotlib.pyplot as plt

# plt.plot()
# ------------------------------------------
# import calendar

# print(calendar.calendar(2025))
# ------------------------------------------
# import datetime

# print(datetime.datetime.now())
# ------------------------------------------
# import time

# print(3)
# time.sleep(1)
# print(2)
# time.sleep(1)
# print(1)
# time.sleep(3)
# print('Start game')


# st = time.time()
# print([i for i in range(1000000)])
# et = time.time()
# print(et - st)
# ------------------------------------------
# import random

# random.seed(2)
# print(random.randint(1, 100))

# print(random.random())
# print(random.gauss())
# print(random.randint(-50, 36))
# print(random.randrange(1, 100, 6))
# print(random.choice(('python', 'java', 'c++')))
# ------------------------------------------
# import os

# print(os.listdir())
# os.system('cls')
# ------------------------------------------
# import sys

# print(int(sys.argv[1]) + int(sys.argv[2]))
# print('Hello', sys.argv[1])
# ------------------------------------------
# x = 10
# y = 4
# if x > y:
#     print('x is max!!!')
# else:
#     print('y is max!!!')

# x = int(input('Enter x: '))
# y = int(input('Enter y: '))
# if x > y:
#     print('x is max!!!')
# elif x == y:
#     print('Equal')
# else:
#     print('y is max!!!')

# harc = input('Andzrev e te voch: ')
# if harc == 'Ayo':
#     print('Shat lav mna tany python ara')
# else:
#     harc2 = input('Cankanum es lvanal meqenan: ')
#     if harc2 == 'Ayo':
#         print('Inch avto lval python ara')
#     else:
#         print('Apsos vor ches lvanum')


# x = int(input('Enter x: '))
# y = int(input('Enter y: '))
# if x > y:
#     print('x is max!!!')
# elif x == y:
#     print('Equal')
# else:
#     print('y is max!!!')


# x = int(input('Enter x: '))
# y = int(input('Enter y: '))

# a = int(input('Enter a: '))
# b = int(input('Enter b: '))

# if x > y:
#     print('x is max')

# if a > b:
#     print('a is max')

# ----------------------------------------------------
# import random
# import time

# name = input('Enter your name: ')
# start = input(f'Hello {name} are you ready?\nYes or No===>')
# if start == 'Yes':
#     print('3️⃣')
#     time.sleep(2)
#     print('2️⃣')
#     time.sleep(2)
#     print('1️⃣')
#     time.sleep(2)
#     print('🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮 START GAME 🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮🎮')
#     pc_points = 0
#     user_points = 0
#     print('--------------------------- ROUND 1  ----------------------------')
#     pc = random.randint(0, 5)
#     user = int(input('Enter number in range(0-5): '))
#     if user == pc: # round 1 user = 1, pc = 0
#         user_points += 1
#         print(f'---> Win user <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:1 💻:0')
#         print('--------------------------- ROUND 2 ----------------------------')
#         pc = random.randint(0, 5)
#         user = int(input('Enter number in range(0-5): '))
#         if user == pc: # round 2 user = 2, pc = 0
#             user_points += 1
#             print(f'---> Win user <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:2 💻:0')
#             print('🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉 WIN USER END GAME 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉')
#         else: # round 2 user = 1, pc = 1
#             pc_points += 1
#             print(f'---> Win pc <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:1 💻:1')
#             print('--------------------------- ROUND 3 ----------------------------')
#             pc = random.randint(0, 5)
#             user = int(input('Enter number in range(0-5): '))
#             if user == pc: # round 3 user = 2, pc = 1
#                 user_points += 1
#                 print(f'---> Win user <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:2 💻:1')
#                 print('🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉 WIN USER END GAME 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉')
#             else: # round 3 user = 1, pc = 2
#                 pc_points += 1
#                 print(f'---> Win pc <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:1 💻:2')
#                 print('🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉 WIN PC END GAME 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉')
#     else: # round 1 user = 0, pc = 1 
#         pc_points += 1
#         print(f'---> Win pc <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:0 💻:1')
#         print('--------------------------- ROUND 2 ----------------------------')
#         pc = random.randint(0, 5)
#         user = int(input('Enter number in range(0-5): '))
#         if user == pc: # round 2 user = 1, pc = 1
#             user_points += 1
#             print(f'---> Win user <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:1 💻:1')
#             print('--------------------------- ROUND 3 ----------------------------')
#             pc = random.randint(0, 5)
#             user = int(input('Enter number in range(0-5): '))
#             if user == pc: # round 3 user = 2, pc = 1
#                 user_points += 1
#                 print(f'---> Win user <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:2 💻:1')
#                 print('🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉 WIN USER END GAME 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉')
#             else: # round 3 user = 1, pc = 2
#                 pc_points += 1
#                 print(f'---> Win pc <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:1 💻:2')
#                 print('🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉 WIN PC END GAME 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉')
#         else: # round 2, user = 0, pc = 2
#             pc_points += 1
#             print(f'---> Win pc <---\nuser = {user}, pc = {pc}\n\t| user points = {user_points}, pc points = {pc_points} |\n score 👤:0 💻:2')
#             print('🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉 WIN PC END GAME 🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉')
# else:
#     print('❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌ EXIT ❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌❌')
# -------------------------------------------------------------------------------
# text = 'aeiou'
# let = input('Enter letter: ').lower()
# if let in text:
#     print('vowel')
# else:
#     print('consonant')
# -------------------------------------------------------------------------------
