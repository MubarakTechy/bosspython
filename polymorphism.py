try:
    class Animal:
        def __init__(self, name, sound, habitat, color, gender):
            self.name = name
            self.sound = sound
            self.habitat = habitat
            self.color = color
            self.gender = gender

        def  animal_details(self):
            return (f"This animal name  is {self.name} it makes {self.sound} sound  it lives in {self.habitat}  its color is {self.color}  its gender is {self.gender}")

    class Dog(Animal):
        pass

    class Cat(Animal):
        def animal_details(self):
            return (f"This cat  name  is {self.name}. It makes a {self.sound} sound, lives in {self.habitat}, has {self.color} fur, and is {self.gender}.")

    class Bird(Animal):
        def animal_details(self):
            return (f"This  bird  name is  {self.name}. It chirps with a {self.sound} sound, inhabits {self.habitat}, has {self.color} feathers, and is {self.gender}.")
        
    class Fish(Animal):
        def animal_details(self):
            return (f"This fish name is  {self.name}. It makes a {self.sound} sound, lives in {self.habitat}, has {self.color} scales, and is {self.gender}.")
        
    class Lion(Animal):
        def animal_details(self):
            return (f"This Lion name is   {self.name}. It roars with a {self.sound} sound, inhabits {self.habitat}, has a {self.color} mane, and is {self.gender}.")
    class monkey(Animal):
        def animal_details(self):
            return (f"This Monekey name is  {self.name}. It chatters with a {self.sound} sound, lives in {self.habitat}, has {self.color} fur, and is {self.gender}.")


    gdog = Dog("Buddy", "Bark", "Domestic", "Brown", "Male")
    ct = Cat("Whiskers", "Meow", "Domestic", "White", "Female")
    brd = Bird("Tweety", "Chirp", "Trees", "Yellow", "Male")
    fsh = Fish("Nemo", "Blub", "Ocean", "Orange", "Male")
    Ln = Lion("Simba", "Roar", "Savannah", "Golden", "Male")
    mnk = monkey("George", "Chatter", "Jungle", "Brown", "Male")

    for All in (gdog, ct, brd, fsh, Ln, mnk):
        print(All.animal_details()) 
        print("\n")

except Exception as e:
    print(f"An error occurred: {e}")