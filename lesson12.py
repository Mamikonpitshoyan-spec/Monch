# number = int(input("Enter your number"))
# print([i for i in range(1, number + 1) if number % i ==0])



# summa = 0
# count = 0
# mylist = []
# while True:
#     number = input("enter your number")
#     if number == '':
#         break
#     else:
#         number = int(number)
#         mylist.append(number)
#         summa += number 
#         count += 1
# mean = summa / count 
# small_list = []
# large_list = []      
# for i in mylist:
#     if i < mean:
#         small_list.append(i)
#     else:
#         large_list.append(i) 
# print(mean)        
# print(small_list + large_list)           




# x = [1, 2, 3, 4]
# mylist = [[]]
# for i in range(0, len(x)):
#     for j in range(i + 1 , len(x)+1):
#         mylist.append(x[i:j])
# mylist.sort(key = len)        
# print(mylist) 
# ----------------------------------------------------------------------
# mylist = [7, 4, 10, -6, 3, 2, 5, 9]
# for i in range(0, len(mylist)):
#     for j in range(i + 1, len(mylist)):
#         if mylist[i] > mylist[j]:
#             mylist[i],mylist[j] = mylist[j],mylist[i]
# print(mylist)            
# --------------------------------------------------------------------------------
# mylist = [150, -1, 170, 160, -1, -1, 190, 180]
# for i in range(0, len(mylist)):
#     for j in range(i + 1,len(mylist)):
#         if mylist[i] > mylist[j] and mylist[i] != mylist[j] >= 0:
#             mylist[i],mylist[j] = mylist[j], mylist[i]
#             continue
# print(mylist)        
# --------------------------------------------------------------------------------
# mylist = [150, -1, 170, 160, -1, -1, 190, 180]
# newlist = [i for i in mylist if i != -1]
# newlist.sort()
# i = 0
# j = 0
# while i < len(mylist):
#     if mylist[i] == -1:
#         i += 1
#     else:
#         mylist[i] = newlist[j]
#         i += 1
#         j += 1
# print(mylist)            














