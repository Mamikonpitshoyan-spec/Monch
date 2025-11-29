# 149
# try:
#     filename = input("Enter your file ")

#     with open(filename , 'r' , encoding= 'utf-8') as f1:
#         lines = f1.read().split('\n') 
#         count = 0
#         for line in lines:
#             print(line)
#             count += 1
#             if count == 10:
#                 break
# except FileNotFoundError:
#     print('Error:file not found')

# ----------------------------------------------------------------------
# 150
# try:
#     filename = input("Enter your file ")

#     with open(filename , 'r' , encoding= 'utf-8') as f1:
#         lines = f1.read().split('\n') 
#         count = 0
#         for line in lines:
#             print(line)
#             count += 1
#         if count >= 10:
#             print(lines[-10:])
#         else:
#             print('Error')    

                
# except FileNotFoundError:
#     print('Error:file not found')
# ----------------------------------------------------------------------
# 151
# try:
#     file_input = input("Enter your files (separated by space): ")
#     files = file_input.split() 
#     if not files:
#         print("cheq tvel file")
        
#     else:
#         for filename in files:
#             try:
#                 with open(filename, 'r', encoding='utf-8') as f1:
#                     print(f1.read(), end='')  
#             except FileNotFoundError:
#                 print(f"Error: file {filename} not found")
# except:
#     print("Something wronge")    
# ----------------------------------------------------------------------
# 152   

     

                





                
             
            

