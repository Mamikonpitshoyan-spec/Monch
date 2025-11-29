# 45
         
# numbers = []
# while True:
#     x = input("Enter your number: ")
    
#     if x == "":
#         break
#     c = int(x)
#     if c  > 1 :
#         for i in range(2, int(c**0.5) + 1):
#             if c % i == 0:
#                 break
#         else:
#             numbers.append(c)   
       
# print(numbers)     


# nermucel_tiv = int(input("Enter number: "))

# poqr_tver = []
# mec_tver = []

# for j in numbers:
#     if j < nermucel_tiv:
#         poqr_tver.append(j)
#     elif j > nermucel_tiv:
#         mec_tver.append(j)
# print(f"Poqr tvern en {poqr_tver}\nMec tvern en {mec_tver}")   
# --------------------------------------------------------------------
# 46
# try:
#     filename = input("Enter your file: ")

#     with open(filename, 'r', encoding='utf-8') as f1:
        
#         lines = f1.read().replace('\n', ' ').split(' ')
#         counts = {}  

#         for line in lines:
#             if line in counts:
#                 counts[line] += 1
#             else:
#                 counts[line] = 1
#         print(counts)        
# except FileNotFoundError:
#     print('Error:file not found')  
# --------------------------------------------------------------------
# 47






# --------------------------------------------------------------------
# 48
# your_text = input("enter your text: ").upper()

# if your_text == your_text[::-1]:
#      print(True)
# else:
#     print(False)    
# --------------------------------------------------------------------
# 49
# text_ = input("Enter your text ").lower()
# search = input("Vor tarn es uzum gtnel? ")
# count = 0
# for i in range(0, len(text_)):
    
#     if search == text_[i]:
#         count += 1
# print(count)    
# --------------------------------------------------------------------
# 50
# try:
#     filename = input("Enter your file: ")

#     with open(filename, 'r', encoding='utf-8') as f1:
#         text = f1.read().replace('\n', ' ').upper()  

#         vowels = "AEIOU"
#         vowel_count = 0

#         for i in text:
#             if i in vowels:
#                 vowel_count += 1

#     print("Total number of vowels:", vowel_count)

# except FileNotFoundError:
#     print('Error: file not found')















              

