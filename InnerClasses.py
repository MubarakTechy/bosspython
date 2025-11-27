# create a class of human being create a inner class call part of the body..

try:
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

            def description(self):
                return (
                    
                    f"Head: {self.head}\n"
                    f"Hand: {self.hand}\n"
                    f"Eyes: {self.eyes}\n"
                    f"Leg: {self.leg}"
                )

            def intro(self, human):
                return (
                    f"My name is {human.name}, I am {human.age} years old.\n"
                    f"My body parts are:{self.description()}"
                )
    HB = Humanbeing("Adam Cole", 30)
    BP = HB.BodyPart(1, 2, 2, 2)

    print(BP.description())
    print(BP.intro(HB))
except:
    print("an error occured")


