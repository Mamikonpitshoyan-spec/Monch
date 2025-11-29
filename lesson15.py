# x = [3, 2, 0, 1, 2]
# i = 0
# while True:
#     if i == len(x) - 1:  
#         print(True)
#         break
#     elif i >= len(x):
#         print(False)
#         break
#     elif x[i] == 0 and i < len(x) - 1:
#         print(False)
#         break
#     else:
#         i += x[i]
# -------------------------------------------
text = '({}{}[[[]]])'
dict_ = {
    '(':')', '{':'}', '[':']'
}
mylist = list(text)
newlist = []
for i in range(0, len(mylist)):
    if mylist[i] in '([{':
        newlist.append(dict_[mylist[i]])
    elif i == len(mylist) and len(newlist) >= 1:
        print(False)
        break
    elif len(newlist) >= 1 and mylist[i] == newlist[-1]:
        newlist.pop()
else:
    if newlist == []:
        print(True)
    else:
        print(False)
# -------------------------------------------
# x = [
#     [1, 2, 3],
#     [6, 5, 4],
#     [7, 8, 9]
# ]
# print(x[0] + x[1][::-1] + x[2])
# x = [x[i] if i % 2 == 0 else x[i][::-1] for i in range(0, len(x))]
# print([i for i in x for i in i])
# -------------------------------------------
# list1 = [7, 4, 1, 2, 3, 6, 5]
# list2 = [2, 3, 6]
# list_ = []
# for i in range(0, len(list1)):
#     for j in range(i + 1, len(list1) + 1):
#         list_.append(list1[i:j])
# print(list2 in list_)
# -------------------------------------------
# x = {2}
# print(type(x))
# x = set()
# ---------------------------------------
# {'a':1, 'b':2}
# {2, 1, 4, 4}
# ---------------------------------------
# set1 = {7, 10, 4, 5, 2, 2, 16, 3}
# print(set1)
# ---------------------------------------
# set1 = {'a', 'b'}
# set1.add('c')
# set1.discard('b')
# print(set1)
# ---------------------------------------
# set1 = {1, 2, 3, 4, 5}
# set2 = {12, 23, 37, 11}
# print(set2.issubset(set1))
# print(set1.issuperset(set2))
# print(set1.intersection(set2))
# print(set1.difference(set2))
# print(set2.difference(set1))
# print(set1.isdisjoint(set2))
# ---------------------------------------

# for i in range(10, 100):
#     if (i % 10) * (i // 10) * 3 == i:
#         print(i)




# for i in range(10, 100):
#     if int(str(i)[0]) * int(str(i)[1]) * 3 == i:
#         print(i)

# s = "   fly me   to   the moon  "
# s = s.split()
# print(len(s[-1]))

# symbol = {
#     "I" : 1,
#     "V" : 5,
#     "X" : 10,
#     "L" : 50,
#     "C" : 100,
#     "D" : 500,
#     "M" : 1000,
# }
# text = "LIV"
# num = 0
# for i in (len(text)):
#     num += symbol[i]
# print(num)




