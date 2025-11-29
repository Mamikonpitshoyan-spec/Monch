# class human:
#     def __init__(self,name,age):

#         self.name = name
#         self.__age = age

#     def info(self) :
#         return f'{self.name},{self.__age}' 






# -------------------------------------------------------------------------------------
#                             kisatt
# class BankAccount:
#     def __init__(self,account_number,balance = 0):
#         self.__account_number = account_number
#         self.__balance = balance
#         self.transactions = []
#     def deposit(self,amount):
#         self.__balance += amount
#         self.transactions.append(f'Deposit: +${amount}')
#     def withdraw(self,amout):
#         if self.__balance >= amout:
#             self.__balance += amout
#             self.transactions.append(f'Withdraw: -${amout}')
#         else:
#             print("No money")

#     def transfer(self,other_account,amount):
#         if self.__balance   >= amount:
#             self.__balance -= amount
#             self.transactions.append(f'Transfer to {other_account.__account_number}:-${amount}')
#             other_account.__ba  
        
        
# -------------------------------------------------------------------------------------
#                            kisat
# import math

# class Vector:
#     def __init__(self,value):
#         self.value = value

#     def _check_lenght(self,other):
#         return  len(self.value) != len(other.values)


#     def add(self,other):
#         if not self._check_lenght(other):
#             return "Error:Vectors nor =="
#         else:
#             return Vector([self.value[i]+other.values[i] for i in range(0,len(self.value)) ])






# import math

# class Vector:
#     def __init__(self, value):
#         self.value = value

#     # проверка длины
#     def _check_length(self, other):
#         return len(self.value) != len(other.value)

#     def add(self, other):
#         if self._check_length(other):
#             return "Error"
#         return Vector([self.value[i] + other.value[i] for i in range(len(self.value))])

#     def subtract(self, other):
#         if self._check_length(other):
#             return "Error"
#         return Vector([self.value[i] - other.value[i] for i in range(len(self.value))])

#     def dot(self, other):
#         if self._check_length(other):
#             return "Error"
#         return sum(self.value[i] * other.value[i] for i in range(len(self.value)))

#     def norm(self):
#         return math.sqrt(sum(x*x for x in self.value))

#     # проверка равенства
#     def equals(self, other):
#         return self.value == other.value

#     # минимальный фикс для Codewars строк
#     def __str__(self):
#         return "(" + ",".join(str(x) for x in self.value) + ")"

#     __repr__ = __str__  # чтобы print и внутри списков тоже красиво

