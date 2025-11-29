# x = 4
# y = 'hello'
# z = [1, 2, 3]
# k = True
# y = range(1, 10)
# u = (1, 2, 3)
# j = 7.3


# my_list =['Hp', 'Asus', 'Dell', 'Mac', 'Lenovo']
# print('Mac' in my_list)

# password = input('Enter password:  ')
# if len(password) < 8:
#     print('Not Strong :(')
# else:
#     numbers = 0
#     symbols = 0
#     for i in password:
#         if i.isdigit():
#             numbers += 1
#         elif i.isalpha():
#             continue
#         else:
#             symbols += 1
#     if numbers >= 2 and symbols >= 2:
#         print('Strong password :)')
#     else:
#         print('Not Strong :(')

# link = 'https://www.youtube.com/watch?v=RRW2aUSw5vU'
# # print(link[link.index('=') + 1:])
# link = link.split('=')
# print(link[-1])

# text = 'ANNA'
# print(text == text[::-1])

# text = 'Barev'
# print(list(text))

# print(' '.join([i for i in input('Enter numbers: ').split(' ') if int(i) % 2 == 0]))
# ------------------------------------------------------
# import random

# users1 = ['Hayk', 'Vahe', 'Ani', 'Mary', 'Armen']
# users2 = ['Hayk', 'Vahe', 'Ani', 'Mary', 'Armen']
# final_list = []
# while users1 != []:
#     u1 = random.choice(users1)
#     u2 = random.choice(users2)
#     if u1 == u2 and len(users1) == len(users2) == 1:
#         users1 = ['Hayk', 'Vahe', 'Ani', 'Mary', 'Armen']
#         users2 = ['Hayk', 'Vahe', 'Ani', 'Mary', 'Armen']
#         final_list = []
#     elif u1 == u2:
#         continue
#     else:
#         users1.remove(u1)
#         users2.remove(u2)
#         final_list.append(f'{u1} --> {u2}')
# for i in final_list:
#     print(i)
# ------------------------------------------------------
# mylist = [2, 2, 2, 1, 7, 1, 2, 5, 9, 6, 6, 6, 1]
# for i in range(len(mylist) - 1, -1, -1):
#     if mylist.count(mylist[i]) > 1:
#         mylist.pop(i)
# print(mylist)
# ------------------------------------------------------
# matrix = [[1, 2], [3, 4]]
# copied_matrix = matrix[:]
# copied_matrix[0][0] = 99
# print(matrix)
# ------------------------------------------------------
# x = [1, 2, 3]
# y = x
# y.append(7)
# print(x)
# ------------------------------------------------------
# x = [10, 2, 3]
# x.sort()
# ------------------------------------------------------
# x = [10, 2, 3]
# x = sorted(x)
# print(x)
# ------------------------------------------------------

# myList = []
# while True:
#     word = input("enter word: ")
#     if word == "":
#         break
#     myList.append(word)
#     for i in myList:
#         if myList.count(i) > 1:
#             myList.remove(i)
# for i in myList:
#     print(i)
# ------------------------------------------------------
# myList = []
# while True:
#     word = input("enter word: ")
#     if word == "":
#         break
#     elif word not in myList:
#         myList.append(word)
# for i in myList:
#     print(i)
# ------------------------------------------------------

# a = int(input("number: "))
# s = 0
# i = 1
# while i < a:
#     if a % i == 0:
#         s += i
#     i += 1
# if s == a:
#     print("kataryal", a)
# else:
#     print("kataryal che")
# ------------------------------------------------------
# mylist = []
# for i in range(1, 10001):
#     summ = 0
#     for j in range(1, i // 2 + 1):
#         if i % j == 0:
#             summ += j
#     if summ == i:
#         mylist.append(i)
# print(mylist)
# ------------------------------------------------------
master = ['♥', '♦', '♣', '♠']
qarter = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
kalod = [i + j for i in master for j in qarter]
print(kalod)