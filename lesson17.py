# ----------------------------------------------------
# def calendar(d, m, y):
#     m_list = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#     if y % 4 == 0:
#         m_list[1] = 29
#     return sum(m_list[:m - 1]) + d
# print(calendar(23, 10, 2025))
# ----------------------------------------------------
# def reverse_calendar(count, y):
#     m = 0
#     m_list = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#     if y % 4 == 0:
#         m_list[1] = 29
#     while count > m_list[m]:
#         count -= m_list[m]
#         m += 1
#     return f'{y}:{m + 1}:{count}'
# print(reverse_calendar(296, 2025))
# ----------------------------------------------------
# import random

# def random_number():
#     return f'{random.randint(0, 9)}{random.randint(0, 9)} {chr(random.randint(65, 90))}{chr(random.randint(65, 90))} {random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}'
# print(random_number())
# ----------------------------------------------------
# [1, 2, 3, 4, 5]
# [1, [2, 3, [4, [[5, 6], [[7, 8, 9, [10]]]]]]]
# ----------------------------------------------------
# factorial = 1
# n = 5
# for i in range(1, n + 1):
#     factorial *= i
# print(factorial)
# --------------------------------------------------------


# def factorial(n): # 4
#     if n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
#     # 5 * factorial(4)
#     # 5 * 4 * factorial(3)
#     # 5 * 4 * 3 * factorial(2)
#     # 5 * 4 * 3 * 2 * factorial(1)
#     # 5 * 4 * 3 * 2 * 1
# print(factorial(5))
# -----------------------------------------------------
# def fib(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fib(n - 2) + fib(n - 1)
#     # fib(4) + fib(5)
#     # fib(2) + fib(3) + fib(5)
#     # fib(0) + fib(1) + fib(3) + fib(5)
#     # 0 + 1 + fib(3) + fib(5)
#     # 0 + 1 + fib(1) + fib(2) + fib(5)
#     # 0 + 1 + 1 + fib(2) + fib(5)
#     # 0 + 1 + 1 + fib(0) + fib(1) + fib(5)
#     # 0 + 1 + 1 + 0 + 1 + fib(5)
#     # 0 + 1 + 1 + 0 + 1 + fib(3) + fib(4)
#     # 0 + 1 + 1 + 0 + 1 + fib(1) + fib(2) + fib(4)
#     # 0 + 1 + 1 + 0 + 1 + 1 + fib(2) + fib(4)
#     # 0 + 1 + 1 + 0 + 1 + 1 + fib(0) + fib(1) + fib(4)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + fib(4)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + fib(2) + fib(3)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + fib(0) + fib(1) + fib(3)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + fib(3)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + fib(1) + fib(2)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + 1 + fib(2)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + 1 + fib(0) + fib(1)
#     # 0 + 1 + 1 + 0 + 1 + 1 + 0 + 1 + 0 + 1 + 1 + 0 + 1 = 8
# print(fib(6))
# -----------------------------------------------------
# def prime_list(mylist):
#     if mylist == []:
#         return []
#     elif mylist[0] % 2 == 0:
#         return prime_list(mylist[1:])
#     # prime_list([5])
#     else:
#         return [mylist[0]] + prime_list(mylist[1:])
#     # [7] + [1] + [5] + []
# print(prime_list([7, 4, 1, 2, 6, 5]))

# --------------------------------------------------------

# def factorial(n): # 4
#     if n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
#     # 5 * factorial(4)
#     # 5 * 4 * factorial(3)
#     # 5 * 4 * 3 * factorial(2)
#     # 5 * 4 * 3 * 2 * factorial(1)
#     # 5 * 4 * 3 * 2 * 1
# print(factorial(5))

# --------------------------------------------------------

# def sum_of_numbers(mylist):
#     if mylist == []:
#         return 0
#     else:
#         return mylist[0] + sum_of_numbers(mylist[1:])
#     # 2 + sum_of_numbers([3, 1, 2, 1])
#     # 2 + 3 + sum_of_numbers([1, 2, 1])
#     # 2 + 3 + 1 + sum_of_numbers([2, 1])
#     # 2 + 3 + 1 + 2 + sum_of_numbers([1])
#     # 2 + 3 + 1 + 2 + 1 + sum_of_numbers([])
#     # 2 + 3 + 1 + 2 + 1 + 0
# print(sum_of_numbers([2, 3, 1, 2, 1]))
# --------------------------------------------------------

# def decode(mylist):
#     if mylist == []:
#         return []
#     else:
#         return [mylist[0]] * mylist[1] + decode(mylist[2:])
# print(decode(["A", 12, "B", 4, "A", 6, "B", 1]))
# ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "B", "B", "A", "A", "A", "A", "A", "A", "B"]
# --------------------------------------------------------
# def dec_to_binary(n):
#     if n == 0:
#         return ""
#     else:
#         return dec_to_binary(n // 2) + str(n % 2)
# #        dec_to_binary(9) + '0'
# #        dec_to_binary(4) + '10'
# #        dec_to_binary(2) + '010'
# #        dec_to_binary(1) + '0010'
# #        '' + '10010' = '10010'
# print(dec_to_binary(18))

# ------------------- ՏՆԱՅԻՆ ---------------------------
# ex. 1
# x = [2, 2, 2, 3, 1, 4, 4, 5, 7, 1, 2, 2, 2, 3, 3]
# [3, 1, 1, 2, 1, 1, 1, 3, 2]
# [1, 2, 1, 3, 1, 1]
# [1, 1, 1, 1, 2]
# [4, 1]
# [1, 1]
# >>> [2]
# ----------------------------------------------------------
# ex. 2
# x = ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "B", "B", "A", "A", "A", "A", "A", "A", "B"]
# >>> ["A", 12, "B", 4, "A", 6, "B", 1]
# ----------------------------------------------------------
# ex. 3
# mylist = ['flower', 'flow', 'flight']
# >>> fl
# ----------------------------------------------------------



