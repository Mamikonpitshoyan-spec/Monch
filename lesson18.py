# ex. 1
# x = [2, 2, 2, 3, 1, 4, 4, 5, 7, 1, 2, 2, 2, 3, 3]
# [3, 1, 1, 2, 1, 1, 1, 3, 2]
# [1, 2, 1, 3, 1, 1]
# [1, 1, 1, 1, 2]
# [4, 1]
# [1, 1]
# >>> [2]
# -------------------------------------------------------------------------
# def prime_list(mylist, count=1, newlist=[]):
#     if len(mylist) == 1 and len(newlist) == 0:
#         return [count]
#     elif len(mylist) == 0 and len(newlist) == 1:
#         return newlist
#     elif len(mylist) == 1 and len(newlist) >= 1:
#         return prime_list(newlist + [count], count=1, newlist=[])
#     elif mylist[0] == mylist[1]:
#         return prime_list(mylist[1:], count + 1, newlist)
#     else:
#         return prime_list(mylist[1:], count=1, newlist=newlist + [count])

# x = [2, 2, 2, 3, 1, 4, 4, 5, 7, 1, 2, 2, 2, 3, 3]
# print(prime_list(x))
# -------------------------------------------------------------------------
# ex. 2

# def decode(mylist, count=1):
#     if len(mylist) == 1:
#         return mylist + [count]
#     elif mylist[0] == mylist[1]:
#         return decode(mylist[1:], count + 1)
#     else:
#         return [mylist[0], count] + decode(mylist[1:], count=1)
# x = ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "B", "B", "A", "A", "A", "A", "A", "A", "B", "B", "B"]
# print(decode(x))
# -------------------------------------------------------------------------
# ex. 3
# def max_prefix(mylist, index=1):
#     if index == len(mylist):
#         return mylist[0]
#     elif mylist[0] == mylist[index][:len(mylist[0])]:
#         return max_prefix(mylist, index + 1)
#     else:
#         mylist[0] = mylist[0][:-1]
#         return max_prefix(mylist, index=1)
# mylist = ['flower', 'flow', 'flight']
# print(max_prefix(mylist))
# -------------------------------------------------------------------------
# def coin(count, amount):
#     if count == 0 or amount == 0:
#         return count == amount
#     return coin(count - 1, amount - 25) or coin(count - 1, amount - 10) or coin(count - 1, amount - 5) or coin(count - 1, amount - 1)
# print(coin(8, 67))
# -------------------------------------------------------------------------
# def extra_list(mylist):
#     if mylist == []:
#         return []
#     elif type(mylist[0]) == int:
#         return [mylist[0]] + extra_list(mylist[1:])
#     else:
#         return extra_list(mylist[0]) + extra_list(mylist[1:])

# mylist =  [1, [2, 3], [4, [5, [6, 7]]], [[[8], 9], [10]]]
# print(extra_list(mylist))
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# -------------------------------------------------------------------------
# def find_name(text):
#     nato = {
#         "A": "Alfa",   "B": "Bravo",   "C": "Charlie", "D": "Delta",
#         "E": "Echo",   "F": "Foxtrot", "G": "Golf",    "H": "Hotel",
#         "I": "India",  "J": "Juliett", "K": "Kilo",    "L": "Lima",
#         "M": "Mike",   "N": "November","O": "Oscar",   "P": "Papa",
#         "Q": "Quebec", "R": "Romeo",   "S": "Sierra",  "T": "Tango",
#         "U": "Uniform","V": "Victor",  "W": "Whiskey", "X": "X-ray",
#         "Y": "Yankee", "Z": "Zulu"
#     }
#     if text == '':
#         return ''
#     else:
#         return nato[text[0]] + " " + find_name(text[1:])

# text = input('Enter text: ').upper()
# print(find_name(text))
# -------------------------------------------------------------------------
