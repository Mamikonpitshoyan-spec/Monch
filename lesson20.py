# import sys

# print("Hello", sys.argv[1])

# --------------------------------------------------
# mylist = [7, 4, 1, 10, 5, 6, 2, 3, 7]
# print([i for i in mylist if i < 5], [i for i in mylist if i >= 5])
# --------------------------------------------------
# with open('new.txt', 'r') as file:
#     mylist = file.read().split('\n')
# dict_ = {i:mylist.count(i) for i in mylist}
# with open('newfile.txt', 'a') as file:
#     for i in dict_:
#         file.write(f'{dict_[i]} {i}\n')
# --------------------------------------------------
# mylist = [
#     [-2.0, -1.0, -0.5, -0.5],
#     [-1.0, -0.5, 0.5 ,-0.5],
#     [-1.0, 0.5,  1.0 ,-0.5],
#     [-1.0, -0.5, -0.5, -1.0]
# ]
# summ = 0
# count = 0
# for i in mylist:
#     for j in i:
#         if j < 0:
#             summ += j * -1
#             count += 1
# print(round(summ / count, 2))
# --------------------------------------------------
# text = 'racecar'
# print(text == text[::-1])
# --------------------------------------------------
# def count_occurrences(let, word):
#     return word.count(let)
# print(count_occurrences(input('Enter letter: '), input('Enter word: ')))
# --------------------------------------------------
# text = 'barev xumb jan'
# vowels = 'aeiou'
# for i in text:
#     if i in vowels:
#         print(i, end='')
# --------------------------------------------------
# import random

# users = ['Arno', 'Albert', 'Babken', 'Hrach', 'Albert Avan', 'Mamikon', 'Stepan', 'Lusine', 'Grigori']
# random.shuffle(users)
# print(f'Group1 -> {users[:3]}\nGroup2 -> {users[3:6]}\nGroup3 -> {users[6:]}')



def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(even_or_odd(17))