# x = ['a', 'b', 'c']
# x.remove('b')
# -------------------------------------------------

# from random import randint


# print(randint(5, 10))

# -------------------------------------------------

# x = [7, 8, 5, 4]
# summ = 0
# for i in x:
#     summ += i
# print(summ)

# -------------------------------------------------

# x = [7, 8, 5, 4]
# print(sum(x))

# -------------------------------------------------


# x = {'D': 56, 'E': 12, 'F': 69, 'C': 45, 'B': 23, 'A': 67}
# print({i:x[i] for i in sorted(x, key=x.get, reverse=True)[:3]})
# -------------------------------------------------

# x['c'] = 14
# x.setdefault('c', 14)
# -------------------------------------------------

# name = 'Mamikon'
# if name == 'Mamikon':
#     raise Exception('Mamikon masiv exception')
# -------------------------------------------------

# import json

# data = ['Asus', 'Mac', 'Lenovo']
# with open('file.json', 'w') as file:
#     json.dump(data, file)
# -------------------------------------------------


# with open('file.json', 'r') as file:
#     mylist = json.load(file)
# print(mylist[0])

# -------------------------------------------------

# class Person:

#     __name = 'Hrach'

# print(Person._Person__name)
# -------------------------------------------------

# def test(func):
#     def result(mylist):
#         return [func(i[0], i[1]) for i in mylist]
#     return result

# @test
# def myfunc(a, b):
#     return a + b
# print(myfunc([(1, 2), (4, 7), (11, 25)]))

# -------------------------------------------------
# def quick_sort(mylist):
#     if len(mylist) <= 1:
#         return mylist
#     pivot = mylist[0]
#     list1 = [i for i in mylist if i < pivot]
#     list2 = [i for i in mylist if i == pivot]
#     list3 = [i for i in mylist if i > pivot]
#     return quick_sort(list1) + list2 + quick_sort(list3)

# mylist = [10, 5, 1, 3, 8, 9, 1]
# print(quick_sort(mylist))
# -------------------------------------------------
# def all_meetings(a, b, dur):
#     i = 0
#     j = 0
#     results = []

#     while i < len(a) and j < len(b):
#         start = max(a[i][0], b[j][0])
#         end   = min(a[i][1], b[j][1])

#         if end - start >= dur:
#             results.append([start, start + dur])

#         if a[i][1] < b[j][1]:
#             i += 1
#         else:
#             j += 1

#     return results

# slot1 = [[5, 17], [20, 27], [45, 60], [82, 93]]
# slot2 = [[1, 12], [22, 30],[35, 47], [52, 81], [83, 88], [92, 100]]
# duration = 8
# print(all_meetings(slot1, slot2, duration))
# -------------------------------------------------
# mylist = [3, 0, 4, 6, 0, 0, 5, 1, 0, 4, 0, 4]
# newlist = []
# for i in range(len(mylist)):
#     for j in range(i + 1, len(mylist)):
#         newlist.append(min(mylist[i], mylist[j]) * (j - i))
# print(max(newlist))
# -------------------------------------------------
