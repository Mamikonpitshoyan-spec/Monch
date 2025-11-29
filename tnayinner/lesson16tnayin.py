# 85
# def koxmer(a , b):
#     return (a**2 +b**2)**0.5
# a = float(input("Enter number:"))
# b = float(input("Enter number:"))
# print("Patasxany`. ", round(koxmer(a, b), 2))
# -------------------------------------------------
# 88
# def tvery(a, b, c):
#     num = [a , b, c]
#     num.sort()
#     return num[1]
# a = float(input("a:Enter your number= "))
# b = float(input("b:Enter your number= "))
# c = float(input("c:Enter your number= "))
    
# print("Median is ", tvery(a , b, c))
# -------------------------------------------------
# 91
# def amsativ(day, month, year):
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         ardyunq = True
#     else:
#         ardyunq = False

#     day_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#     if ardyunq:
#         day_in_month[1] = 29


#     x = sum(day_in_month[:month - 1]) + day 
#     return x
# day = int(input("Enter day "))
# month = int(input("Enter month "))
# year = int(input("Enter year "))

# print("Григорианский календарь в порядковый",amsativ(day,month,year) )
# -------------------------------------------------
# 94
# def erankyun(a, b, c):
    
#     if a <= 0 or b <= 0 or c <= 0:
#         return False
    
#     if a >= b + c or b >= a + c or c >= a + b:
#         return False
#     return True

# a = float(input("a:Enter your number= "))
# b = float(input("b:Enter your number= "))
# c = float(input("c:Enter your number= "))
# if erankyun(a, b, c):
#     print("✅")
# else:
#     print("❌")    
# -------------------------------------------------
# 109
# def date(day, month, year):
    
#     last_two = year % 100
   
#     if day * month == last_two:
#         return True
#     else:
#         return False
    
# for year in range(1900, 2000) :
#     for month in range(1,13):
#         if month in [1,3,5,7,8,10,12]:
#             days = 31
#         elif  month == 2:
#             days = 28
#         else:
#             days = 30
#         for  day in range(1, days + 1):
#             if date(day, month, year):
#                 print(f"{day}.{month}{year}")           










