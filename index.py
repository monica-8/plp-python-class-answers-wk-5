# Base class
class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        # Default move method (could be abstract or generic)
        print(f"{self.name} is moving in some way.")

# Subclass representing a Dog
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
    
    def move(self):
        print(f"{self.name} the dog is running 🐕.")

# Subclass representing a Fish
class Fish(Animal):
    def __init__(self, name, water_type):
        super().__init__(name)
        self.water_type = water_type  # fresh or saltwater
    
    def move(self):
        print(f"{self.name} the fish is swimming 🐟.")

# Subclass representing a Bird
class Bird(Animal):
    def __init__(self, name, wing_span):
        super().__init__(name)
        self.wing_span = wing_span  # in centimeters
    
    def move(self):
        print(f"{self.name} the bird is flying 🦅.")

# Testing polymorphism
def animal_moves(animals):
    for animal in animals:
        animal.move()

if __name__ == "__main__":
    dog = Dog("Buddy", "Golden Retriever")
    fish = Fish("Nemo", "saltwater")
    bird = Bird("Tweety", 25)

    zoo = [dog, fish, bird]
    animal_moves(zoo)
