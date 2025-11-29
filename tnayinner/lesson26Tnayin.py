# 1
# class century:
#     def __init__(self):
#         self.year = int(input("Enter your year "))

#     def hashvich(self):
#         self.x = (self.year + 99) // 100
#         return self.x

# obj = century()
# print(obj.hashvich()) 
# ------------------------------------------------------
# 2
# class palindrom:
#     def __init__(self):
#         self.text = input("Enter your text ").lower()

#     def stugum(self):
#         if self.text == self.text[::-1]:
#             return True
#         else:
#             return False
# x = palindrom()
# print(x.stugum())            
# ------------------------------------------------------
# 3
# class LaRgest:
#     max_number = 0
#     number = 0
#     def __init__(self):
#         self.list1 = [3, 6, -2, -5, 7, 3]

#     def stugum(self):    
#         LaRgest.max_number = self.list1[0] * self.list1[1]
#         for i in range(1, len(self.list1)-1):
#             LaRgest.number = self.list1[i] * self.list1[i+1]
#             if LaRgest.number > LaRgest.max_number:
#                 LaRgest.max_number = LaRgest.number
#         return f'largest number is {LaRgest.max_number}'

# larg  = LaRgest()
# print(larg.stugum())   
# ------------------------------------------------------
# 4
# class erkarutyun:
#     max_len = 0
#     longest_text = []

#     def __init__(self):
#         self.text_ = ["adkk","aa","vjnjsn","abc"]
    
    
#     def stugum(self):
#         for i in self.text_:
#             if len(i) >= erkarutyun.max_len :
#                 erkarutyun.max_len = len(i)
#                 erkarutyun.longest_text.append(i)
#         return erkarutyun.longest_text

# txt = erkarutyun()
# print(txt.stugum())            
# ------------------------------------------------------
# 5
# class LuckyTicket:
#     def __init__(self):
#         self.number = input("Enter ticket number: ")

#     def is_lucky(self):
#         s = self.number
#         half = len(s) // 2

#         left = sum(int(x) for x in s[:half])
#         right = sum(int(x) for x in s[half:])

#         if left == right:
#             return f"{self.number} → Lucky ticket!"
#         else:
#             return f"{self.number} → Not lucky."
# ticket = LuckyTicket()
# print(ticket.is_lucky())
# ------------------------------------------------------
# 6
# class SortByHeight:
#     def __init__(self, a):
#         self.a = a

#     def sortByHeight(self):
#         newlist = sorted([x for x in self.a if x != -1])  
#         j = 0
#         for i in range(len(self.a)):
#             if self.a[i] != -1:
#                 self.a[i] = newlist[j]
#                 j += 1
#         return self.a
# a = [-1, 150, 190, 170, -1, -1, 160, 180]
# obj = SortByHeight(a)
# print(obj.sortByHeight())
# ------------------------------------------------------
# 7
# class weight:
    
#     def __init__(self,a):
#         self.a = a
#     def gumarum(self):
#         self.team1 = 0
#         self.team2 = 0
        
#         for i in range(len(self.a)):
#             if i % 2 == 0:
#                 self.team1 += self.a[i]
#             else:
#                 self.team2 += self.a[i]
#         return    [self.team1,self.team2]
# a =  [50, 60, 60, 45, 70]
# w = weight(a)
# print(w.gumarum())             




