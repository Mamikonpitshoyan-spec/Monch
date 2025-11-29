# --------------------------------------------------------------------------
# shrjanneri hatum kisat


# import math
# class kordinatner:
#     def __init__(self,x = 0,y = 0,r = 1):
#         self.x = x
#         self.y = y  
#         self.r = r
#     def S(self):
#         return math.pi * self.r ** 2
#     def L(self):
#         return math.pi * self.r ** 2
#     def maximize(self,k):
#         self.r *= k
#     def intersection(self,other_circle) :
#         d = math.sqrt((self.x - other_circle.x)**2 + (self.y - other_circle.y)**2)
#         if d <= self.r +other_circle.r:
#             return True
#         else:
#             return False
# c1 = kordinatner()
# c2 = kordinatner(3, 4, 2)
# c1.maximize(4)
# print(c1.intersection(c2))        
            
        




# --------------------------------------------------------------------------
# kisat

# class student:
#     def __init__(self,name,group,gnahatakan):
#         self.name = name
#         self.group = group
#         self.gnahatakan = gnahatakan
#         self.mijin_tvab = sum(gnahatakan)/len(gnahatakan )
# students = [
#     student("Vardanyan Haykaram",321,[9,8,10,7,6]),
#     student("Kasamanyan Maria",331,[7,4,8,6,6]),
#     student("Grigoryan Vahagn", 331,[6,6,6,7,8]),
#     student("Bedrosyants Anahit",331,[8,9,7,8,8])

# ]

# dict_ = {i.name: i.mijin_tvab}
# for i in range(students):
#     for j in range(len(student[:-1])):


    



    
      
    



# --------------------------------------------------------------------------
# covid
# import math
# class covid:
#     def  __init__(self,jermastichan):
#         self.jermastichan  =jermastichan
        



#     def stugum(self):
#         if self.jermastichan * math.pi >= 120 and     self.jermastichan * math.pi <= 128:
#             return "Duq covid ov eq hivand"
#         else:
#             return "Duq aroxj eq"
# Mamikon = covid(38)
# print(Mamikon.stugum())        

# --------------------------------------------------------------------------



# 2 xaxacoxneri kyanq


# import random

# class kraoci:
#     def __init__(self,):
#         self.hp = 100

#     def kyanqi_hanum(self , other_player):
#         other_player.hp -= 20

# player1 = kraoci()
# player2 = kraoci()
# while True:
#     if player1.hp <= 0:
#         print("Player 2 win")
#         break
#     elif player2.hp <= 0:
#         print("Player 1 win")  
#         break
#     print(f'player1 {player1.hp}\nPlayer2 {player2.hp}')
#     player_ = random.choice(['p1','p2'])

#     if player_ == 'p1':
#         player1.kyanqi_hanum(player2)
#     else:
#         player2.kyanqi_hanum(player1)

