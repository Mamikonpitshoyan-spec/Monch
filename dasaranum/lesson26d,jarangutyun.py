# Kisat
class home:
    money = 100
    food = 50
    food_for_cat = 30
    dirty = 0

class Human:
    def __init__(self,name):
        self.name = name
        self.hungry = 30
        self.happy = 100
    def eat(self, count):
        self.hungry += count
        home.food -= count
    def like_cat(self):
        self.happy += 5
        self.hungry -= 10       
        
        


class Man(Human):
    def play(self):
        self.hungry -=10
        self.happy += 20
    def work(self):
        self.hungry -= 10
        home.money += 150

            




class Wife(Human):
    def buy_product(self,count,cat_count):
        home.money -= count
        home.money -= cat_count
        self.hungry -= 10

    def buy_shub(self):
        home.money -= 350
        self.hungry -= 10




class Animal:   
    def __init__(self,name):
        self.name = name
        self.hungry = 30
    def eat(self,count):
        self.hungry += count*2

    def sleep(self):
        self.hungry -= 10

class Cat(Animal):

    def pokel_aboyner(self):
        self.hungry -= 10
        home.dirty += 5

h1 = Man("Haykaram") 
w1 = Wife("Anna")
c1 = Cat("Pushok")       

Man_method = ['eat','play', 'work','like_cat']
Wife_method = ['eat','buy_prod','buy_shub','clean','like_cat']
Cat_method = ['eat','sleep','pokel_aboy']


        
    

 
    

