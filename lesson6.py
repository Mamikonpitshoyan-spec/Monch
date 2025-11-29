# even_numbers = 0
# odd_numbers = 0
# for i in range(1, 101):
#     if i % 2 == 0:
#         even_numbers += 1
#     else:
#         odd_numbers += 1
# print(even_numbers, odd_numbers)
# -------------------------------------------------
# n1 = 0
# n2 = 1 
# for i in range(40):
#     print(n1)
#     n1, n2 = n2, n1 + n2
# -------------------------------------------------
# n = int(input('Enter number:  '))
# fact = 1
# for i in range(1, n + 1):
#     fact *= i
# print(fact)
# -------------------------------------------------
# for i in range(1, 6):
#     print(i)
# -------------------------------------------------
# i = 1
# while i < 6:
#     print(i)
#     i += 1
# -------------------------------------------------
# i = 1
# while True:
#     if i == 6:
#         break
#     else:
#         print(i)
#         i += 1
# -------------------------------------------------
# while True:
#     number = int(input('Enter number: '))
#     if number == 129:
#         break
# -------------------------------------------------
# summ = 0
# while True:
#     number = int(input('Enter number: '))
#     if number == 0:
#         break
#     else:
#         summ += number
# print(summ)
# ----------------------------------------------------
# summ = 0
# while True:
#     number = input('Enter number: ')
#     if number == '':
#         break
#     else:
#         summ += int(number)
# print(summ)
# ----------------------------------------------------

# kassa = 0
# while True:
#     age = input('Enter age: ')
#     if age == '':
#         break
#     else:
#         age = int(age)
#         if 0 < age <= 3:
#             continue
#         elif 3 < age <= 12:
#             kassa += 14
#         elif 12 < age <= 65:
#             kassa += 23
#         else:
#             kassa += 18
# print(kassa)

# ----------------------------------------------------

# n = int(input('Enter size: '))
# count = 0
# while True:
#     if n <= 12:
#         break
#     else:
#         n /= 2
#         count += 1
# print(count * 2)
# ----------------------------------------------------
# import random

# user_points = 0
# pc_points = 0
# while True:

#     if user_points == 3:
#         print(f'Win user!!!')
#         break
#     elif pc_points == 3:
#         print('Win pc!!!!')
#         break

#     pc = random.choice(('Rock', 'Paper', 'Scissors'))
#     user = input('Rock, Paper, Scissors:  ')
#     if (user == 'Rock' and pc == 'Paper') or (user == 'Paper' and pc == 'Scissors') or (user == 'Scissors' and pc == 'Rock'):
#         pc_points += 1
#         print(f'Win pc:\nuser = {user}, pc = {pc}\nuser points = {user_points}, pc points = {pc_points}')
#     elif (pc == 'Rock' and user == 'Paper') or (pc == 'Paper' and user == 'Scissors') or (pc == 'Scissors' and user == 'Rock'):
#         user_points += 1
#         print(f'Win user:\nuser = {user}, pc = {pc}\nuser points = {user_points}, pc points = {pc_points}')
#     else:
#         print(f'Equal continue game:\nuser = {user}, pc = {pc}\nuser points = {user_points}, pc points = {pc_points}')
#         continue
# ----------------------------------------------------
# n = int(input('Enter number:  '))
# for i in range(2, n // 2 + 1):
#     if n % i == 0:
#         print('Parz che')
#         break
# else:
#     print('Parz e')
# ----------------------------------------------------
# pi = 3
# a, b, c = 2, 3, 4
# for i in range(0, 15):
#     pi += (4 / (a * b * c)) * (-1) ** i
#     a, b, c = a + 2, b + 2, c + 2
# print(pi)
# ----------------------------------------------------
