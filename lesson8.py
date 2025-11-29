# for i in range(0, 6):
#     for j in range(i, 10 + i + 1, 2):
#         print(f'{j:>4}', end='')
#     print()

# n = int(input('Enter n: '))
# for i in range(1, n + 1):
#     for _ in range(i):
#         print(i, end=' ')
#     print()


# a = int(input('Enter a: '))
# b = int(input('Enter b: '))
# for i in range(0, a):
#     for j in range(0, b):
#         if j == 0 or j == b - 1:
#             print('|', end='')
#         elif i == 0 or i == a - 1:
#             print('-', end='')
#         else:
#             print(' ', end='')
#     print()


# n = int(input('Enter number: '))
# for i in range(0, n + 1):
#     for j in range(0, n + 1):
#         if i == j or i + j == n:
#             print('^', end='')
#         else:
#             print(' ', end='')
#     print()


# n = int(input('Enter number: '))
# for i in range(1, n + 1):
#     for j in range(1, 2 * n):
#         if n >= i + j or j - i > n - 1:
#             print(' ', end='')
#         else:
#             print('#', end='')
#     print()



n = int(input('Enter number: '))
x = 1
for i in range(1, n + 1):
    for j in range(1, 2 * n):
        if n >= i + j or j - i > n - 1:
            print('   ', end='')
        elif (i % 2 == 0 and j % 2 != 0) or (i % 2 != 0 and j % 2 == 0):
            print(f'{x:>4}', end='')
            x += 2
        else:
            print('   ', end='')
    print()

