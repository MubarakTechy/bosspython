#create a class of a person  and  protect the person's age and girlfriend name using encapsulation
try:
    class Person:
        def __init__(self, name , age, girlfriend_name):
            self.name = name
            self._age = age  
            self.__girlfriend_name = girlfriend_name  

        def get_age(self):
            return self._age , self.__girlfriend_name
        
        def set_girlfriend_name(self, girlfriend_name):
            self.__girlfriend_name = girlfriend_name

    nm = Person("John", 25, "Alice")
    nm.set_girlfriend_name("Emma")
    print(nm.get_age())
    
  
except Exception as e:
    print(f"An error occurred: {e}")

