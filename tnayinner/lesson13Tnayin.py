# 136
# data = {
#     'a':12,
#     'b':21,
#     'c':45,
#     'd':12
# }
# value = int(input("which numbers you want finde ?  "))
# keys = []
# for key in data:
#     if  data[key] == value:
#         keys.append(key)  
# print("All keys is ",value, keys)            


# 137
# import random
# results = {}
# for i in range(1000):
#     kubik1 = random.randint(1 , 6)
#     kubik2 = random.randint(1 , 6)
#     ynd_gumary = kubik1 + kubik2

#     if ynd_gumary in results:
#         results[ynd_gumary] += 1
#     else:
#         results[ynd_gumary] = 1    


# havanakanutyuny = { 2: 2.78,
#                     3: 5.56,
#                       4: 8.33,
#                         5: 11.11,
#                           6: 13.89,
#     7: 16.67,
#       8: 13.89, 
#       9: 11.11, 
#       10: 8.33, 
#       11: 5.56, 
#       12: 2.78
# }        
# print("Summa | count | percent | teory (%)")
# print("-----------------------------------")

# for summa in range(2, 13):
#     count = results.get(summa , 0)
#     percent = count / 1000 * 100
#     print(f"{summa:>5} | {count:>7} | {percent:>7.2f}% | {havanakanutyuny[summa]:>9.2f}%")




# 138
# keyboard_ = {
#     'A': '2', 'B': '22', 'C': '222',
#     'D': '3', 'E': '33', 'F': '333',
#     'G': '4', 'H': '44', 'I': '444',
#     'J': '5', 'K': '55', 'L': '555',
#     'M': '6', 'N': '66', 'O': '666',
#     'P': '7', 'Q': '77', 'R': '777', 'S': '7777',
#     'T': '8', 'U': '88', 'V': '888',
#     'W': '9', 'X': '99', 'Y': '999', 'Z': '9999',
#     ' ': '0',
#     '.': '1', ',': '11', '?': '111', '!': '1111', ':': '11111'
    
# }


# text = input("Enter your text = ")
# resultat = ""

# for char in text.upper():
#     if char in keyboard_:
#         resultat += keyboard_[char]
# print(resultat)        

    

