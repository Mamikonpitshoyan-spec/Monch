# import msvcrt
# import random
# import os

# a = int(input("enter a: "))
# b = int(input("enter b: "))
# monkeyI = random.randint(1, a - 2)
# monkeyJ = random.randint(1, b - 2)
# bananaI = random.randint(1, a - 2)
# bananaJ = random.randint(1, b - 2)
# bombI = random.randint(1, a - 2)
# bombJ = random.randint(1, b - 2)
# count = 0
# points = 3
# bomb_count = 0
# while True:
#     if points == 0:
#         print('🩸🩸🩸🩸🩸🩸🙊🩸🩸🩸🩸🩸🩸')
#         break
#     x = msvcrt.getwche().lower()
#     if x == "a":
#         monkeyJ -= 1
#     elif x == "d":
#         monkeyJ += 1
#     elif x == "w":
#         monkeyI -= 1
#     elif x == "s":
#         monkeyI += 1
#     else:
#         break
#     os.system('cls')
#     if monkeyI == bananaI and monkeyJ == bananaJ:
#         count += 1
#         bananaI = random.randint(1, a - 2)
#         bananaJ = random.randint(1, b - 2)
#     if monkeyI == 0 or monkeyI == a - 1 or monkeyJ == 0 or monkeyJ == b - 1:
#         points -= 1
#         monkeyI = random.randint(1, a - 2)
#         monkeyJ = random.randint(1, b - 2)
#     if monkeyI == bombI and monkeyJ == bombJ:
#         points -= 1
#         monkeyI = random.randint(1, a - 2)
#         monkeyJ = random.randint(1, b - 2)
#         bombI = random.randint(1, a - 2)
#         bombJ = random.randint(1, b - 2)
#     for i in range(0, a):
#         for j in range(0, b):
#             if j == 0 or j == b - 1:
#                 print("🧱", end="")
#             elif i == 0 or i == a - 1:
#                 print("🧱", end="")
#             elif i == monkeyI and j == monkeyJ:
#                 print("🐒", end="")
#             elif i == bananaI and j == bananaJ:
#                 print("🍌", end="")
#             elif bombI == i and bombJ == j and count >= 3:
#                 print("💣", end="")
#             else:
#                 print(". ", end="")
#         print()
#     print(f'Score: {count * "🍌"}')
#     print(f'Heart: {points * "♥️ "}')
    
# -------------------------------------------------------------------
# x = ('a', True, (1, 2, 3))
# print(x)
# print(type(x))

# x = [7, 2, 1, 61]
# print(x)
# -------------------------------------------------------------------
# x = [7, -6, 10, 22, 74, 12, 3]


# x = 'Barev'
# x = x.upper()
# print(x)
# -------------------------------------------------------------------


# x = [7, -6, 10, 22, 74, 12, 3]
# x.sort(reverse=True)
# print(x)
# -------------------------------------------------------------------

# x = ['e', 'c', 'a']
# x.sort(reverse=True)
# print(x)
# -------------------------------------------------------------------

# x = ['Python', 'programming', 'python', 'java', 'JS']
# x.sort()
# print(x)
# -------------------------------------------------------------------

# x = ['Python', 'programming', 'python', 'java', 'JS']
# x.sort(key=len, reverse=True)
# print(x)
# -------------------------------------------------------------------


# x = ['Python', 'programming', 'python', 'java', 'JS']
# x[1] = 'xyz'
# print(x)
# -------------------------------------------------------------------


# x = ['a', 't', 'b', 'd']
# x.append('p')
# x.append('l')
# print(x)
# x.insert(2, 'k')
# print(x)
# -------------------------------------------------------------------


# x = ['a', 't', 'b', 'd']
# x.pop(1)
# x.remove('b')
# del x[1:]
# print(x)
# -------------------------------------------------------------------

# x = ['a', 't', 'b', 'd']
# x.clear()
# del x[::]
# print(x)

# -------------------------------------------------------------------


# x = 10
# y = x
# y += 5
# print(x)
# -------------------------------------------------------------------


# x = [1, 2, 3]
# y = x.copy()
# y = x[:]
# y = list(x)
# y.append(4)
# print(x)
# -------------------------------------------------------------------

# x = ['a', 'e', 'a', 'b', 'c', 'a']
# print(x.count('a'))
# print(x.index('a'))
# for i in range(0, len(x)):
#     if x[i] == 'a':
#         print(i)

# -------------------------------------------------------------------

# x = [2, 3, 1]
# y = [4, 4]
# x.extend(y)
# print(x)
# print(x + y)
# -------------------------------------------------------------------

# text = 'python'
# print(list(text))
# -------------------------------------------------------------------


# mylist = ['python', 'programming']
# print(' '.join(mylist))
# -------------------------------------------------------------------

# text = 'p y t h o n'
# print(text.split(' '))
# -------------------------------------------------------------------


# mylist = [7, 10, 12, 3, 6, 5, 18, 9]
# newlist = []
# for i in mylist:
#     if i % 2 == 0:
#         newlist.append(i)
# print(newlist)
# -------------------------------------------------------------------


# mylist = [7, 10, 12, 3, 6, 5, 18, 9]
# print([i for i in mylist if i % 2 == 0])
# -------------------------------------------------------------------


# mylist = [7, 10, 12, 3, 6, 5, 18, 9]
# newlist = []
# for i in mylist:
#     if i % 2 == 0:
#         newlist.append('Even')
#     else:
#         newlist.append('Odd')
# print(newlist)

# -------------------------------------------------------------------
# mylist = [7, 10, 12, 3, 6, 5, 18, 9]
# print(['Even' if i % 2 == 0 else 'Odd' for i in mylist])
# -------------------------------------------------------------------
# mylist = [7, 4, 10, 2, 3, 6]
# art = 1
# for i in mylist:
#     art *= i
# print(art)
# -------------------------------------------------------------------
# mylist = [2, 2, 4, 8, 6, 10, 4, 1, 5, 7, 9, 3, 2, 4, 10]
# for i in mylist.copy():
#     if i % 2 == 0:
#         mylist.remove(i)
# print(mylist)
# -------------------------------------------------------------------
# mylist = [2, 2, 4, 8, 6, 10, 4, 1, 5, 7, 9, 3, 2, 4, 10]
# for i in range(len(mylist) - 1, -1, -1):
#     if mylist[i] % 2 == 0:
#         mylist.pop(i)
# print(mylist)
# -------------------------------------------------------------------
# mylist = ['hello', 'python', 'programming', 'best',  'hi', 'very best', 'team']
# mylist.sort(key=len)
# print(len(mylist[0] + mylist[-1]))
# -------------------------------------------------------------------
# mylist = [7, 4, 7, 4, 6, 1, 1, 3, 9, 9, 5, 5, 2, 6]
# for i in mylist:
#     if mylist.count(i) == 1:
#         print(i)
# -------------------------------------------------------------------
