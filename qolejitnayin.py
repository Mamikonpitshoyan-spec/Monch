# students = {
#     "Armen": [8, 9, 7],
#     "Hayk": [10, 6, 9],
#     "Aramais": [7, 6, 4],
#     "Vardan": [8, 8, 7]
# }

# while True:
#     name = input("Name  ")
#     if name.lower() == "stop":
#         break

#     if name not in students:
#         students[name] = []

#     grade = int(input("gnahatakan "))
#     students[name].append(grade)
    

# list_ = list(students.values())

# print("verjnardyunq:")
# print(students)

# all_grades = []
# for i in list_:
#     all_grades += i
#     ynd = sum(all_grades) / (len(all_grades))

# print("\n📊 bolor tivern = ", sum(all_grades))
# print("📋 qanak = ", len(all_grades))
# print(f'{ynd:2f}')








# class Student:

#     def __init__(self, name,  lessons):
#         self.name = name
        
#         self.lessons = lessons

#     def get_mean(self):
#         return sum(self.lessons) / len(self.lessons)

# students = [Student('Vahan',  [10, 4, 5, 1, 2]),
#             Student('Marat',  [5, 4, 7, 8, 9]),
#             Student('Hrach',  [1, 1, 1, 1, 1])]
# dict_ = {i.name: i.get_mean() for i in students}
# for name in sorted(dict_, key=dict_.get, reverse=True):
#     print(name, dict_[name])








