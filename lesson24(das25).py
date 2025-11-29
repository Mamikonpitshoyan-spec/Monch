# class Student:

#     def __init__(self, name, point):
#         self.name = name
#         self.point = point

# students = [
#     Student('Hrach', [10, 10, 10]), 
#     Student('Mamikon', [9, 9, 1]),
#     Student('Albert Avan', [4, 7, 8])
# ]
# --------------------------------------------------
# import random

# class Player:

#     def __init__(self):
#         self.h = 100

#     def kill(self, other_player):
#         other_player.h -= 20

    
# player1 = Player()
# player2 = Player()
# while True:
#     if player1.h <= 0:
#         print('Win player 2')
#         break
#     elif player2.h <= 0:
#         print('Win player 1')
#         break
#     print(f'Player 1 {player1.h}\nPlayer 2 {player2.h}')
#     player_ = random.choice(['p1', 'p2'])
#     if player_ == 'p1':
#         player1.kill(player2)
#     else:
#         player2.kill(player1)


# --------------------------------------------------

# class Home:

#     food = 50



# class User:
    
#     def __init__(self):
#         pass

#     def eat(self, count):
#         Home.food -= count
# --------------------------------------------------

# import math

# class Circle:

#     def __init__(self, x=0, y=0, r=1):
#         self.x = x
#         self.y = y
#         self.r = r

#     def S(self):
#         return math.pi * self.r ** 2
    
#     def L(self):
#         return 2 * math.pi * self.r
    
#     def maximize(self, k):
#         self.r *= k

#     def intersection(self, other_circle):
#         d = math.sqrt((self.x - other_circle.x) ** 2 + (self.y - other_circle.y) ** 2)
#         if d <= self.r + other_circle.r:
#             return True
#         else:
#             return False
        
# c1 = Circle()
# c2 = Circle(3, 4, 2)
# c1.maximize(4)
# print(c1.intersection(c2))
# --------------------------------------------------

class Student:

    def __init__(self, name,  lessons):
        self.name = name
        
        self.lessons = lessons

    def get_mean(self):
        return sum(self.lessons) / len(self.lessons)

students = [Student('Vahan',  [10, 4, 5, 1, 2]),
            Student('Marat',  [5, 4, 7, 8, 9]),
            Student('Hrach',  [1, 1, 1, 1, 1])]
dict_ = {i.name: i.get_mean() for i in students}
print(sorted(dict_, key=dict_.get, reverse=True))
# --------------------------------------------------
