# Activity 2: Polymorphism Challenge!

class Animal:
    # Create an animal with a name
    def __init__(self, name):
        self.name = name

    # Define a generic move method
    def move(self):
        print("Generic move")

class Car:
    # Define how a car moves
    def move(self):
        print("Driving 🚗")

class Plane:
    # Define how a plane moves
    def move(self):
        print("Flying ✈️")

# Polymorphism in action
car = Car()
plane = Plane()

car.move()  # Output: Driving 🚗
plane.move()  # Output: Flying ✈️

# Create a list with different objects
animals = [Animal("Generic Animal"), Car(), Plane()]

# Call move on each object demonstrating
for animal in animals:
    animal.move()