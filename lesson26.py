# class Truck:

#     def __init__(self, model, year, trailer):
#         self.model = model
#         self.year = year
#         self.trailer = trailer

#     ...
#     ...
#     ...


# class Transport:

#     def __init__(self, model, year):
#         self.model = model
#         self.year = year

#     def delivery(self):
#         return 'Transport class delivery method'
        

# class Truck(Transport):
    
#     def __init__(self, model, year, trailer):
#         super().__init__(model, year)
#         self.trailer = trailer

#     def delivery(self):
#         return 'Truck class delivery method'

# class Moped(Transport):
    
#     def __init__(self, model, year, IndianDrivers):
#         super().__init__(model, year)
#         self.IndianDrivers = IndianDrivers

#     def delivery(self):
#         return 'Moped class delivery method'

# class Car(Transport):
    

#     def delivery(self):
#         return 'Car class delivery method'

#     def drift(self):
#         return 'Car class drift method'


# class SportCar(Car):

#     def __init__(self, model, year, hp):
#         super().__init__(model, year)
#         self.hp = hp


# class HyperCar(Car):

#     def __init__(self, model, year, n_m):
#         super().__init__(model, year)
#         self.n_m = n_m


# class SovetCar(HyperCar):

#     def __init__(self, model, year, n_m):
#         super().__init__(model, year, n_m)

# t1 = Truck('Volvo', 2020, True)
# t2 = Truck('MAN', 2017, False)
# m1 = Moped('Suzuki', 2003, ['Raja', 'Hajit', 'Vigi'])
# c1 = Car('Lada Priora', 2017)
# c2 = Car('Honda Elantra', 2048)
# c3 = Car('Honda Pilot', 2020)
# print(c1.delivery())
# print(c2.delivery())
# print(t1.delivery())
# print(t2.delivery())
# print(m1.delivery())

# ------------------------------------------------------------------

# class Human:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# class Programmer(Human):

#     def __init__(self, name, age, notebook):
#         Human.__init__(self, name, age)
#         self.notebook = notebook


# class Mechanic(Human):

#     def __init__(self, name, age, kluchneri_nabor):
#         Human.__init__(self, name, age)
#         self.kluchneri_nabor = kluchneri_nabor


# class Engineer(Human):

#     def __init__(self, name, age, plata):
#         Human.__init__(self, name, age)
#         self.plata = plata

# class Mamikon(Programmer, Mechanic, Engineer):

#     def __init__(self, name, age, notebook, kluchneri_nabor, plata, spartifka, aknoc):
#         Programmer.__init__(self, name, age, notebook)
#         Mechanic.__init__(self, name, age, kluchneri_nabor)
#         Engineer.__init__(self, name, age, plata)
#         self.spartifka = spartifka
#         self.aknoc = aknoc
# ------------------------------------------------------------------
# import random

# class Home:

#     money = 100
#     food = 50
#     food_for_cat = 30
#     dirty = 0

# class Human:

#     def __init__(self, name):
#         self.name = name
#         self.hungry = 30
#         self.happy = 100

#     def eat(self, count):
#         self.hungry += count
#         Home.food -= count

#     def like_cat(self):
#         self.happy += 5
#         self.hungry -= 10


# class Husband(Human):

#     def play(self):
#         self.hungry -= 10
#         self.happy += 20

#     def work(self):
#         self.hungry -= 10
#         Home.money += 150

# class Wife(Human):

#     def buy_products(self, count, cat_count):
#         Home.money -= count
#         Home.money -= cat_count
#         self.hungry -= 10

#     def buy_shub(self):
#         Home.money -= 350
#         self.hungry -= 10
#         self.happy += 60

#     def clean(self, count):
#         Home.dirty -= count
#         self.hungry -= 10

# class Animal:

#     def __init__(self, name):
#         self.name = name
#         self.hungry = 30

#     def eat(self, count):
#         self.hungry += count * 2

#     def sleep(self):
#         self.hungry -= 10

# class Cat(Animal):

#     def pokel_aboyner(self):
#         self.hungry -= 10
#         Home.dirty += 5



# h1 = Husband('Mamikon')
# w1 = Wife('Qrist')
# c1 = Cat('Murzik')

# Husband_methods = ['eat', 'play', 'work', 'like_cat']
# Wife_methods = ['eat', 'buy_products', 'buy_shub', 'clean', 'like_cat']
# Cat_methods = ['eat', 'sleep', 'pokel_aboyner']
# for i in range(365):
#     h = random.choice(Husband_methods)
#     w = random.choice(Wife_methods)
#     c = random.choice(Cat_methods)
#     print(f'----------- Day {i} ---------------')
#     print(f'Home\n\tmoney {Home.money}, food {Home.food}, food for cat {Home.food_for_cat}, Dirty {Home.dirty}')
#     print(f'Human\n\thungry {h1.hungry}, happy {h1.happy}')
#     print(f'Wife\n\thungry {w1.hungry}, happy {w1.happy}')
#     print(f'Cat\n\thungry {c1.hungry}')
#     if h == 'eat':
#         h1.eat(random.randint(1, 30))
#     elif h == 'play':
#         h1.play()
#     elif h == 'work':
#         h1.work()
#     elif h == 'like_cat':
#         h1.like_cat()
    
# ------------------------------------------------------------------

    
