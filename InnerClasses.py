# create a class of human being create a inner class call part of the body..

class Humanbeing:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    class BodyPart:
        def __init__(self, head, hand, leg, eyes):
            self.head = head
            self.hand = hand
            self.leg = leg
            self.eyes = eyes

        def descrite(self):
            return f"Head:{self.head}\n Hand:{self.hand}\n  Eyes:{self.eyes}\n   Leg:{self.leg}"
        
        
        def intro(self,body_part):
            return f"My name is {self.name}, I am {self.age} years old.\n\ and my part of body is {body_part()} "
        

HB = Humanbeing("Adam cole", 30)
BP = HB.BodyPart(1, 2, 2, 2)

print(BP.descrition())

