# class Car:

#     def drive():
#         pass

#     def drift():
#         pass

#     def parking():
#         pass

# class Human:

#     name = 'Mamikon'
#     age = 17
#     proff = 'Programmer'

#     def eat():
#         pass

#     def work():
#         pass

#     def sleep():
#         pass

#     def walk():
#         pass

# h1 = Human()


# data = {
#     'a':10
# }

# x = 4
# y = int(9)

# x = [1, 2, 3]
# y = list((1, 2, 3))


# class Human:

#     def __init__(self, name, age, proff):
#         self.name = name
#         self.age = age
#         self.proff = proff

#     def about(self):
#         return f'Hello my name is {self.x} I am {self.y} years old\n💻💻💻💻💻 {self.z}'


# h1 = Human('Hrach', 16, 'Programmer')
# print(h1.__dict__)
# h2 = Human('Arno', 15, 'Programmer')
# h3 = Human('Albert', 28, 'Engineer')
# print(h1.about())
# print(h2.about())
# print(h3.about())


# class Rectangle:

#     def __init__(self, a, b):
#         self.a = a
#         self.b = b

#     def S(self):
#         return self.a * self.b
    
#     def P(self):
#         return self.a + self.a + self.b + self.b
    
# r1 = Rectangle(7, 4)
# r2 = Rectangle(1, 3)
# r3 = Rectangle(10, 30)
# print(r1.S())
# print(r1.P())
# print(r2.S())
# print(r2.P())
# print(r3.S())
# print(r3.P())



# class Change:

#     def __init__(self, amd):
#         self.amd = amd

#     def amd_to_rub(self):
#         return self.amd / 4.5
    
#     def amd_to_euro(self):
#         return self.amd / 400
    
#     def amd_to_usd(self):
#         return self.amd / 388
    
# Vardan = Change(500000)
# Hayk = Change(12000000)
# print(type(Vardan))



# class Car:

#     def __init__(self, model, year):
#         self.model = model
#         self.year = year

# car1 = Car('Brabus', 2025)
# print(type(car1))






# class BankAccount:

#     def __init__(self, account_number, balance=0):
#         self.account_number = account_number
#         self.balance = balance
#         self.transactions = []

#     def deposit(self, amount):
#         self.balance += amount
#         self.transactions.append(f'Deposit: +${amount}')

#     def withdraw(self, amout):
#         if self.balance >= amout:
#             self.balance -= amout
#             self.transactions.append(f'Withdraw: -${amout}')
#         else:
#             print('No Money')

#     def transfer(self, other_account, amount):
#         if self.balance >= amount:
#             self.balance -= amount
#             self.transactions.append(f'Transfer to {other_account.account_number}: -${amount}')
#             other_account.balance += amount
#             other_account.transactions.append(f'Transfer from {self.account_number}: +${amount}')
#         else:
#             print('No Money')

#     def generate_statement(self):
#         print(f'Balance = {self.balance}\nHistory = {self.transactions}')
    
#     def get_balance(self):
#         print(self.balance)

#     def clear_transactions(self):
#         self.transactions.clear()

# Hrach = BankAccount('7777 7777 7777 7777', 77777)
# Mamikon = BankAccount('4071 1125 6341 7745', 0)
# Hrach.deposit(10000)
# Hrach.deposit(10000)
# Hrach.withdraw(3500)
# Mamikon.deposit(350)
# Mamikon.deposit(5)
# Mamikon.deposit(7)
# Hrach.transfer(Mamikon, 15000)
# # Hrach.generate_statement()
# Mamikon.generate_statement()
# -----------------------------------------------------------------------
# class TriangleChecker:

#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c

#     def is_triangle(self):
#         try:
#             if self.a > 0 and self.b > 0 and self.c > 0:
#                 if self.a + self.b > self.c and self.b + self.c > self.a and self.a + self.c > self.b:
#                     return "Ура, можно построить треугольник!"
#                 else:
#                     return "Жаль, но из этого треугольник не сделать!"
#             else:
#                 return "С отрицательными числами ничего не выйдет!"
#         except:
#             return "Нужно вводить только числа!"

# t1 = TriangleChecker(3, 4, 5)
# t2 = TriangleChecker('a', 7, 3)
# t3 = TriangleChecker(17, 1, 1)
# t4 = TriangleChecker(-5, -6, 7)
# print(t1.is_triangle())
# print(t2.is_triangle())
# print(t3.is_triangle())
# print(t4.is_triangle())
# -----------------------------------------------------------------------
# class Human:

#     money = 500

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def pay(self):
#         Human.money

    
# h1 = Human('Poghos', 10)
# h2 = Human('Hayk', 22)
# -----------------------------------------------------------------------
