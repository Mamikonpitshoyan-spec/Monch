# 1
# a = 12
# b = 15
# for i in range(1,10**9):
#     if i%a==0 and i%b==0:
#         print(i)
#         break

# a = int(input("a= "))
# b = int(input("b= "))      
# if a > b:
#     for i in range(a, a*b+1,a):
#         if i % b ==0:
#             print(i)
#             break
# elif b>a:
#     for i in range(b,a*b+1,b):
#         if i % a ==0:
#             print(i)
#             break       
# else:
#     print(i)        









# 2
# a = 1
# b = 100
# zuyg = 0
# kent = 0
# for i in range(a , b+1):
#     if i % 2 ==0:
#         zuyg += 1
#         continue

#     else:
#         kent += 1
        
# print(f"zuyg={zuyg}\nkent={kent}")









# 3
# a = 0
# b = 1

# for i in range(1,41):
#     print(i,"---->",a)
#     a, b = b, a+b






# 4
# text = input("Enter text ")
# number = 0
# letters = 0
# chars = 0
# for i in text:
#     if i.isdigit():
#         number += 1
#     elif i.isalpha():
#         letters += 1
#     else:
#         chars += 1
# print(f"Number={number}\nletters={letters}\nChars={chars}")                








# 5
# number = int(input("Enter number: "))
# summ = 0
# for i in str(number):
#     summ += int(i)
# print(summ)





# 6
# a = int(input("a = "))
# fact = 1
# for i in range(1,a+1):
#     fact *= i
# print("fact=",fact)    



# 7
# for i in range(18,21):
#     a = int(input("Enter your age= "))
#     b = input("Your gender is ...")
#     if  a == i and b=='M':
#         print("Its okey")
#     else :
#         print("sorry")  
#         break  

# -----------------------------------------------------------------------------------
# 8 
# grel varjutyun vorum petq e gtnel  bolor 1-n tveri **2 ev heto gumarel bolory irar  


# n = int(input("Enter number: "))
# total = 0
# for i in range(1, n+1):
#     total += i**2
# print("sum of squares from 1 to",n,"=: ",total)    
