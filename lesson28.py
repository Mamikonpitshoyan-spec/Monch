# def dec(func):
#     def wraps_func():
#         print('Hello how are you?')
#         return func()
#     return wraps_func

# @dec
# def func():
#     return 'Barev'


# @dec
# def test_function():
#     return 'Hello'

# print(func())
# print(test_function())
# -------------------------------------------------
# import time

# def timer(func):
#     def wraps_func(*args, **kwargs):
#         '''wraps function'''
#         st = time.time()
#         func(*args, **kwargs)
#         et = time.time()
#         return et - st
#     return wraps_func

# @timer
# def number_s():
#     '''Number s function'''
#     return [i ** 2 for i in range(1000000)]

# @timer
# def number_c():
#     return [i ** 3 for i in range(1000000)]

# @timer
# def number_n(n):
#     return [i ** n for i in range(1000000)]

# print(number_s())
# print(number_c())
# print(number_n(5))
# -------------------------------------------------
# import time

# def sleep(func):
#     def wraps_func(*args, **kwargs):
#         time.sleep(4)
#         return func(*args, **kwargs)
#     return wraps_func


# @sleep
# def hello(name):
#     return f'Hello {name}'

# print(hello('Hrach'))
# -------------------------------------------------
# import datetime


# def logger(func):
#     def wraps_func(*args, **kwargs):
#         try:
#             return func(*args, **kwargs)
#         except Exception as ex:
#             with open('error.log', 'a', encoding='utf-8') as file:
#                 file.write(f'{func.__name__} --- {ex.__class__.__name__} --- {datetime.datetime.now()}\n')
#             return f'Error for {func.__name__} open error.log file'
#     return wraps_func

# @logger
# def func1(a, b):
#     return a + b

# @logger
# def func2(name):
#     return f'Hello {name}'

# @logger
# def func3():
#     return 'a'

# @logger
# def func4(number):
#     return 'Barev' * number

# print(func1(4, 'Hello'))
# print(func2('Babken'))
# print(func3())
# print(func4('a'))
# -------------------------------------------------
# from abc import ABC, abstractmethod

# class Transport(ABC):
    
#     def __init__(self, model, year):
#         self.model = model
#         self.year = year

#     def drive(self):
#         return 'Transport class  driver method'
    
#     def drift(self):
#         return 'Transport class drift method'
    
#     @abstractmethod
#     def delivery(self):
#         return 'Transport class Delivery method'

# class Truck(Transport):

#     def __init__(self, model, year, trailer):
#         super().__init__(model, year)
#         self.trailer = trailer

#     def parking(self):
#         return 'Truck class parking method'
    
#     def delivery(self):
#         return 'Good'
    
# t1 = Truck('MAN', 2020, True)
# print(t1.delivery())
# -------------------------------------------------

# def dec(func):
#     def wraps_func(mylist):
#         return [func(i[0], i[1]) for i in mylist]
#     return wraps_func

# @dec
# def summ(a, b):
#     return a + b
# print(summ([(2, 3), (5, 5), (7, 6), (1, 3)]))
# [5, 10, 13, 4]
# -------------------------------------------------
# data = {'a':2, 'b':2, 'c':3, 'd':4}
# {2:['a', 'b'], 3:['c'], 4:['d']}
# new_data = {}
# for i in data:
#     x = i
#     y = data[i]
#     if y in new_data:
#         new_data[y].append(x)
#     else:
#         new_data[y] = [x]
# print(new_data)
# -------------------------------------------------
