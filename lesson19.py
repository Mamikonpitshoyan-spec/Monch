# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except:
#     print('Error')



# x = int(input('Enter x: '))
# y = int(input('Enter y: '))
# print(x / y) # ZeroDivisionError:
# for i in range(10):
#     print('Hello Group')



# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except:
#     print("Error")
# for i in range(10):
#     print('Hello Group')

# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except ZeroDivisionError:
#     print("mi bajaneq 0 i")
# except ValueError:
#     print("greq menak tver")


# x = int(input('Enter x: '))
# y = int(input('Enter y: '))
# print(x / y)


# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except ZeroDivisionError:
#     print("mi bajaneq 0 i")
# except ValueError:
#     print("greq menak tver")
# else:
#     print('Good program')

# ------------------------------------------------
# try:
#     x = int(input('Enter x: '))
#     y = int(input('Enter y: '))
#     print(x / y)
# except ZeroDivisionError:
#     print("mi bajaneq 0 i")
# except ValueError:
#     print("greq menak tver")
# finally:
#     print('Good program')
# ------------------------------------------------
# f = open('users.txt')
# print(f.read())
# ------------------------------------------------


# f = open('../index.txt')
# print(f.read())

# ------------------------------------------------

# f = open(r"C:\Users\ASUS\Desktop\index.txt")
# f = open("C:\\Users\\ASUS\\Desktop\\index.txt")
# print(f.read())
# ------------------------------------------------

# file = open('users.txt', mode='a')
# file.write('\nMasiv 2')
# file.close()
# ------------------------------------------------


# with open('users.txt', mode='a') as file:
#     file.write('\nMasiv 2')

# ------------------------------------------------

# def head(filename):
#     try:
#         with open(filename, mode='r', encoding='utf-8') as file:
#             text = file.read()
#         return text
#     except FileNotFoundError:
#         return 'No File Error'
# print(head('users.txt'))

# ------------------------------------------------

# with open('lesson.txt', mode='r') as file:
#     print(file.read().split('\n'))
#     print(file.readlines())


# ------------------------------------------------


# def cat(file1, file2):
#     try:
#         with open(file1, 'r', encoding='utf-8') as f1:
#             text = f1.read()
#         with open(file2, 'w', encoding='utf-8') as f2:
#             f2.write(text)
#         return 'Success'
#     except:
#         return 'Error'
# print(cat('users.txt', 'new_file.txt'))

# ------------------------------------------------

# with open('users.txt', 'r', encoding='utf-8') as file:
#     text = file.read().replace('\n', ' ')
# text = text.split(' ')
# text.sort(key=len)
# print(text[-1])

# ------------------------------------------------

# def max_word(filename):
#     try:
#         with open(filename, 'r', encoding='utf-8') as file:
#             mylist = file.read().replace('\n', ' ').split(' ')
#         dict_ = {i:mylist.count(i) for i in mylist}
#         return sorted(dict_, key=dict_.get)[-1]
#     except:
#         return 'Error'
# print(max_word('users.txt'))
# ------------------------------------------------


# with open('new.txt', 'r') as file:
#     text = file.read()
# summ = 0
# for i in text:
#     if i.isdigit():
#         summ += int(i)
# print(summ)
# ------------------------------------------------
