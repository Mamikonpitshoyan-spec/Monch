# 1
# year = int(input("Enter year: "))
# century = (year + 99) // 100
# print("Century", century)
# ---------------------------------------------
# 2
# text = input("Enter your text ").upper()
# if text == text[::-1]:
#     print("True")
# else:
#     print("False")    
# ---------------------------------------------
# 3
# list_ = [3 , 6, -2, -5, 7, 3]
# max_number = list_[0] * list_[1]
# for i in range(1, len(list_)-1):
#     number = list_[i] * list_[i + 1]
#     if number > max_number:
#         max_number = number
# print("Max number is ",max_number)        
# ---------------------------------------------
# 4
# text_ = ["adkk","aa","vjnjsn","abc"]
# max_length = 0
# for i in text_:
#     if len(i) > max_length:
#         max_length = len(i)

# longest_tetx = []
# for i in text_:
#     if len(i) == max_length:
#         longest_tetx.append(i)
# print(f"Longest text is {longest_tetx}\n{max_length}")        
# ---------------------------------------------
# 5
# n = int(input("Enter your numbers "))

# s = str(n)
# kesy = len(s) // 2
# firs_number = 0
# for i in range(kesy):
#     firs_number += int(s[i])

# second_number = 0
# for j in range(kesy,len(s)):
#     second_number += int(s[j])

# is_lucky=firs_number == second_number
# print(is_lucky)
# ---------------------------------------------
# 6
# a = [-1, 150, 190, 170, -1, -1, 160, 180]
# newlist = [i for i in a if i != -1]
# newlist.sort()
# i = 0
# j = 0
# while i < len(a):
#     if a[i] == -1:
#         i += 1
#     else:
#         a[i] = newlist[j]
#         i += 1
#         j += 1
# print(a)            
# ---------------------------------------------
# 7
# primitiv dzevov
# a = [50,60,60,45,70]
# s = []
# first_croup = a[0] + a[2] + a[4]
# second_group = a[1] + a[3]
# s.append(first_croup)
# s.append(second_group)
# print(s)

# myus dzevov

# a = [50,60,60,45,70]
# team1 = 0
# team2 = 0
# for i in range(len(a)):
#     if i % 2 == 0:
#         team1 += a[i]
#     else:
#         team2 += a[i]
# print([team1, team2])            
# ---------------------------------------------

#roman to integer 
# roman = input("Enter Roman number: ").upper()

# values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
#           'C': 100, 'D': 500, 'M': 1000}

# total = 0
# prev = 0

# for ch in reversed(roman):
#     num = values[ch]
#     if num < prev:
#         total -= num
#     else:
#         total += num
#     prev = num

# print(total)
# ---------------------------------------------
# leetcode homework

# n = int(input("Enter your number "))
# number = n
# while number != 1 and number != 4:
#     digits = [int(i) for i in str(number)]
#     number = 0
#     for d in digits:
#         number += d**2



# if number == 1:
#     print(True)
# else:
#     print(False)





        