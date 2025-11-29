# import random


# user = input('Rock Paper Scissors: ')
# pc = random.choice(('Rock', 'Paper', 'Scissors'))
# if (user == 'Rock' and pc == 'Paper') or (user == 'Paper' and pc == 'Scissors') or (user == 'Scissors' and pc == 'Rock'):
#     print('Win pc')
# elif (pc == 'Rock' and user == 'Paper') or (pc == 'Paper' and user == 'Scissors') or (pc == 'Scissors' and user == 'Rock'):
#     print('Win user')
# else:
#     print('Equal')
# ------------------------------------------------------
# cord = input('Enter cordinate: ')
# let = cord[0]
# num = int(cord[1])
# if (let in 'aceg' and num % 2 != 0) or (let in 'bdfh' and num % 2 == 0):
#     print('Black')
# else:
#     print('White')
# ------------------------------------------------------
# for number in range(4, 9):
#     print(number)
# ------------------------------------------
# for i in range(4, 9):
#     print(i)
# ------------------------------------------
# for i in range(-1, -15, -1):
#     print(i)
# ------------------------------------------
# a = 10
# b = 44
# for i in range(a, b + 1):
#     print(i)
# ------------------------------------------
# text = 'python'
# for i in text:
#     print(i)
# ------------------------------------------
# start = int(input('Enter start: '))
# stop = int(input('Enter stop: '))
# count = 0
# for i in range(start, stop + 1):
#     if i % 5 == 0:
#         count += 1
# print(count)
# ------------------------------------------
# for i in 'python':
#     if i == 'o':
#         break
#     else:
#         print(i)
# ------------------------------------------

# for i in 'python':
#     if i == 'o':
#         continue
#     else:
#         print(i)
# ------------------------------------------
# for chicken in '📦📦📦📦🔑📦':
#     if chicken == '🔑':
#         print('Gtel em')
#         break
# else:
#     print('Chka')
# ------------------------------------------
# text = 'python'
# for i in range(0, len(text) - 2):
#     print(text[i] + text[i + 1] + text[i + 2])    
# ------------------------------------------
# text = 'python programming language'
# vowels = 'aeiou'
# count = 0
# for i in text:
#     if i in vowels:
#         count += 1
# print(count)
# ------------------------------------------
# text = input('Enter text: ')
# numbers = 0
# letters = 0
# chars = 0
# for i in text:
#     if i.isdigit():
#         numbers += 1
#     elif i.isalpha():
#         letters += 1
#     else:
#         chars += 1
# print(f'Numbers = {numbers}\nLetters = {letters}\nChars = {chars}')


# for i in range(4, 15):
#     if i % 2 == 0:
#         print(i)

# a = 12
# b = 15
# >>> 60
# ------------------------------------------
# a = int(input('Enter a: '))
# b = int(input('Enter b: '))
# for i in range(1, a * b + 1):
#     if i % a == 0 and i % b == 0:
#         print(i)
#         break
# ------------------------------------------
# a = int(input('Enter a: '))
# b = int(input('Enter b: '))
# if a > b:
#     for i in range(a, a * b + 1, a):
#         if i % b == 0:
#             print(i)
#             break
# elif b > a:
#     for i in range(b, a * b + 1, b):
#         if i % a == 0:
#             print(i)
#             break
# else:
#     print(a)
# ------------------------------------------
# a = int(input('Enter a: '))
# b = int(input('Enter b: '))
# count = 0
# summ = 0
# for i in range(a, b + 1):
#     if i % 2 != 0:
#         summ += i
#         count += 1
# print(summ / count)
# ------------------------------------------
# number = int(input('Enter number: '))
# summ = 0
# for i in str(number):
#     summ += int(i)
# print(summ)
# ------------------------------------------
