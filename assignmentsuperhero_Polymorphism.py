#Assignment 1
#Superhero class

class Superhero:
    def __init__(self, name, power, city):
        self.name = name        
        self.power = power      
        self.city = city        

    def introduce(self):
        print(f"I am {self.name}, my power is {self.power}, and I protect {self.city}!")

    def fight(self):
        print(f"{self.name} is fighting crime in {self.city}!")

# Inheritance 
class SuperVillain(Superhero):
    def fight(self):
        print(f"{self.name} is causing trouble in {self.city}!")

# Creating objects
hero = Superhero("Flash", "Super speed", "Central City")
villain = SuperVillain("Zoom", "Dark speed", "Central City")

# Test methods
hero.introduce()
hero.fight()

villain.introduce()
villain.fight()

#==============================================================================
#Assignment 2
#Polymorphism Challenge
class Car:
    def move(self):
        print("Driving on the road")

class Plane:
    def move(self):
        print("Flying in the sky")

class Boat:
    def move(self):
        print("Sailing on the water")

# Polymorphism with the actual action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()

