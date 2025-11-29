# class Human:

#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age

#     def info(self):
#         return f'My name is {self.name} I am {self.__age} years old'

#     def get_age(self):
#         return self.__age
    
#     def set_age(self, new_age):
#         if new_age > 0:
#             self.__age = new_age

# h1 = Human('Babken', 22)
# h2 = Human('Hrach', 16)
# h1.set_age(24)
# print(h1.get_age())
# print(h1.info())
# print(h2.info())

# public
# protected 
# private

# class BankAccount:

#     def __init__(self, account_number, balance=0):
#         self.__account_number = account_number
#         self.__balance = balance
#         self.transactions = []

#     def deposit(self, amount):
#         self.__balance += amount
#         self.transactions.append(f'Deposit: +${amount}')

#     def withdraw(self, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#             self.transactions.append(f'Withdraw: -${amount}')
        
#     def transfer(self, other_account, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#             self.transactions.append(f'Transfer to {other_account.__account_number}: -${amount}')
#             other_account.__balance += amount
#             other_account.transactions.append(f'Transfer from {self.__account_number}: +${amount}')

#     def get_balance(self):
#         return self.__balance
    
#     def generate_statement(self):
#         print(self.transactions)

#     def clear_transactions(self):
#         self.transactions.clear()


# Hrach = BankAccount('7777 1111 2222 5555', 15000)
# Mamikon = BankAccount('4563 2221 8896 7152')
# Hrach.deposit(15000)
# Hrach.deposit(15000)
# Hrach.deposit(15000)
# Hrach.transfer(Mamikon, 7250)
# print(Hrach.get_balance())
# print(Mamikon.get_balance())


# ------------------------------------------------------------
# import math

# class PaginationHelper:
    
#     def __init__(self, collection, items_per_page):
#         self.collection = collection
#         self.items_per_page = items_per_page
    
#     def item_count(self):
#         return len(self.collection)
    
#     def page_count(self):
#         return math.ceil(len(self.collection) / self.items_per_page)
    
#     def page_item_count(self, page_index):
#         if page_index < 0 or page_index >= self.page_count():
#             return -1
#         elif len(self.collection) % self.items_per_page == 0:
#             return self.items_per_page
#         else:
#             if page_index == self.page_count() - 1:
#                 return len(self.collection) % self.items_per_page
#             else:
#                 return self.items_per_page
    
#     def page_index(self, item_index):
#         if item_index < 0 or item_index >= len(self.collection):
#             return -1
#         else:
#             return item_index // self.items_per_page


# helper = PaginationHelper(['a','b','c','d','e','f'], 4)
# ------------------------------------------------------------

# class Vector:

#     def __init__(self, list):
#         self.list = list

#     def add(self, other_vector):
#         if len(self.list) != len(other_vector.list):
#             return 'Error'
#         return [self.list[i] + other_vector.list[i] for i in range(0, len(self.list))]


# a = Vector([1, 2, 3])
# b = Vector([4, 5, 6])
# print(a.add(b))
# ------------------------------------------------------------
