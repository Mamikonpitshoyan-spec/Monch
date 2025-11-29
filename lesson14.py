# 136, 137, 138, 143, 144, 145 գրքից տնային

# x = {
#     'a':10,
#     'b':20,
#     'c':10,
#     'd':20
# }
# key = input('Enter key: ')
# print(x.get(key))
# value = int(input('Enter value: '))
# print(list(x.values()).count(value))
# print([i for i in x if x[i] == value])
# mylist = []
# for i in x:
#     if value == x[i]:
#         mylist.append(i)
# print(mylist)
# ------------------------------------------
# import random

# data = {i:0 for i in range(2, 13)}
# for _ in range(1000):
#     d1 = random.randint(1, 6)
#     d2 = random.randint(1, 6)
#     data[d1 + d2] += 1
# for i in data:
#     print(f'{i:>2} | {data[i] / 10}%')
# ------------------------------------------
# phone = {
#     '1':'.,?!:',
#     '2':'ABC',
#     '3':'DEF',
#     '4':'GHI',
#     '5':'JKL',
#     '6':'MNO',
#     '7':'PQRS',
#     '8':'TUV',
#     '9':'WXYZ',
#     '0':' ',
# }
# text = input('Enter text:  ').upper()
# for i in text:
#     for j in phone:
#         if i in phone[j]:
#             print((phone[j].index(i) + 1) * j, end='')
# ------------------------------------------
# text1 = 'Hrach'.lower()
# text2 = 'carhh'.lower()
# print({i:text1.count(i) for i in text1} == {i:text2.count(i) for i in text2})
# ------------------------------------------
# text1 = 'William Shakespeare'.lower().replace(' ', '')
# text2 = 'I am a weakish speller'.lower().replace(' ', '')
# print({i:text1.count(i) for i in text1} == {i:text2.count(i) for i in text2})
# ------------------------------------------
# data = {
#     1 :'AEILNORSTU',
#     2 :'DG',
#     3 :'BCMP',
#     4 :'FHVWY',
#     5 :'K',
#     8 :'JX',
#     10:'QZ',
# }
# text = input('Enter text: ').upper() # 'Hayk'
# summ = 0
# for i in text:
#     for j in data:
#         if i in data[j]:
#             summ += j
# print(summ)
# ------------------------------------------
# data = {
#     'a':2, 'b':2, 'c':2, 'd':3, 'e':3, 'f':4
# }
# new_dict = {}
# # 2:['a', 'b', 'c'], 3:['d', 'e'], 4:['f']
# for i in data:
#     x = i
#     y = data[i]
#     if y in new_dict:
#         new_dict[y].append(x)
#     else:
#         new_dict[y] = [x]
# print(new_dict)
# ------------------------------------------
# number = int(input('Enter number: '))
# for i in range(2, number // 2 + 1):
#     if number % i == 0:
#         print('Baxadryal')
#         break
# else:
#     print('Parz e')


# mylist = [4, 4, 7, 1, 2, 1, 7, 5, 7, 9, 9, 6, 4]

# mylist.sort() # n*log(n)
# for i in range(1, len(mylist) - 1): # n
#     if mylist[i - 1] != mylist[i] and mylist[i] != mylist[i + 1]:
#         print(mylist[i])


# text = '(){[]}'

# print(list(text))
# text = '(())[{[]}]'
# text = '(()){{{}}}[]'
# text = '[]{()}'
# text = ')()'
# text = ')('
# text = '([)]{}'

# x = [
#     [1, 2, 3],
#     [6, 5, 4],
#     [7, 8, 9]
# ]

# list1 = [7, 4, 1, 2, 3, 6, 5]
# list2 = [2, 3, 6]