try:
    class Student:
        def __init__(self, name , matric, department , level):
            self.name = name
            self.matric = matric
            self.department = department
            self.level = level
        
        def showInfo(self):
            return f"Student Name: {self.name}\nMatric Number: {self.matric}\nDepartment: {self.department}\nLevel: {self.level} level"

    std_name = input("Enter student name: ")
    std_department = input("Enter student department: ")
    std_matric = input("Enter student matric number: ")
    std_level = int(input("Enter student level: "))
    
    std1 = Student(std_name, std_matric, std_department, std_level) 
        
    print("\n")
    print("\n")
    print("\n")
    print(std1.showInfo())
except ValueError:
    print("Invalid input. Please enter number for matric number and level.")
