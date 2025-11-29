# text = 'RACECAR'
# print(text == text[::-1])
# -------------------------------------------------
# inputList = [3, 6, -2, -5, 7, 3]
# newlist = []
# for i in range(len(inputList) - 1):
#     newlist.append(inputList[i] * inputList[i + 1])
# print(max(newlist))
# -------------------------------------------------
# a = [50, 60, 60, 45, 70]
# summ1 = 0
# summ2 = 0
# for i in range(0, len(a), 2):
#     summ1 += a[i]
# for j in range(1, len(a), 2):
#     summ2 += a[j]
# print([summ1, summ2])
# -------------------------------------------------

# def Hrach():
#     for i in range(10):
#         print('Hrach lavaguyn cragravorox')

# Hrach()
# Hrach()


# def func1():
#     print(10)

# print(func1() * 4)


# def func2():
#     return 10
# print(func2() * 4)



# def f():
#     print(7)

# f() == None

# def f():
#     return 7
# f() == 7

# def func():
#     for i in range(3):
#         print(i)
# func()

# def func():
#     mylist = []
#     for i in range(1, 3):
#         mylist.append(i)
#     return mylist
# print(func())


# def func():
#     return 4 + 5

# print(func())


# def armat(tiv):
#     return tiv ** 0.5
# tiv = int(input('Enter number: '))
# print(armat(tiv))


# def func(x, y):
#     return x + y

# a = 10
# b = 7
# print(func(a, b))


# def func(name='Hrach', age=16):
#     return f'My name is {name} I am {age} years old 🧑‍💻'
# print(func(name='Vardan', age=20))


# def func(*args):
#     return args
# print(func(2, 3, 1, 1, 1, 2))


# def func(**kwargs):
#     return kwargs
# print(func(x=7, y=4, z=6))

# x = 10
# def func():
#     global x
#     x += 5
#     return x
# print(func())

# def func():
#     x = 10
#     x += 5
#     return x
# print(func())


# def f1(a): # 4
#     a += 1 # 5

#     def f2(b): # b = 5
#         return b ** 2 # 25
#     return f2(a)

# print(f1(4))


# x = lambda a, b:a + b
# print(x(7, 4))

# def x(a, b):
#     return a + b
# print(x(7, 4))


# def taxi(km):
#     return round((km * 1000 / 140) * 0.25 + 4, 2)
# print(taxi(float(input('Enter km: '))))

# def delivery(count):
#     return 10.95 + (count - 1) * 2.95
# print(delivery(70))


def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    else:
        return True
    
def next_prime(number):
    number += 1
    while not is_prime(number):
        number += 1
    return number
print(next_prime(15))