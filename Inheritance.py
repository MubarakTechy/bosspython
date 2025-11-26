#create a class  of a car and let lexus inherit from car class and add more features to lexus class
# try:
#     class Car:
#         def __init__(self, brand, year):
#             self.brand = brand
#             self.year = year
#         def start_engine(self):
#             return f"The engine of the {self.year} {self.brand}  is starting."
#     class lexus(Car):
#         pass
#     year = input("Enter car year :")
#     brand = input("Enter car brand: ")
#     # model_version = input("Enter car_version: ")

#     my_car = Car(year, brand)
#     print(my_car.start_engine())
#     n = lexus(year, brand)
#     print(n.start_engine())
# except :
#     print("An error occurred while creating the car object.")

try:
    class Car:
        def __init__(self, color, tyre, brand, glass, seat, door):
            self.colors = color
            self.brands = brand
            self.tyres = tyre
            self.glasses = glass
            self.seats = seat
            self.doors = door

        def properties(self):  
            return (
                f"Car Brand: {self.brands}\n"  f"Car Color: {self.colors}\n"f"Car Tyre: {self.tyres}\n" f"Car Glass: {self.glasses}\n"  f"Car Seats: {self.seats}\n" f"Car Door: {self.doors}"
            )
    
    class Lamborghini(Car):
        def __init__(self, color, tyre, brand, glass, seat, door, boot, engine):
            super().__init__(color, tyre, brand, glass, seat, door)
            self.boot_space = boot
            self.engine_type = engine

        def properties(self):
            check = super().properties()
            return check + f"\nBoot Space: {self.boot_space}\nEngine Type: {self.engine_type}"
   
    c1 = Car("Red", "Michelin", "Toyota", "Tinted", 5, 4)
    print(c1.properties(), "\n")

    lambo = Lamborghini("Yellow", "Pirelli", "Lamborghini", "Clear", 2, 2, "100L", "V12")
    print(lambo.properties())

except Exception as e:
    print(f"An error occurred: {e}")
