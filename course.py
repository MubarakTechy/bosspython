# write a python script with a dictionary that store courses requirements for user to input course name and get the requirements for that course
import re
courses = {
   "computer science": ["Mathematics", "English", "Physics", "Computer", "Further Mathematics"],
   "agricultural science": ["Biology", "Chemistry", "Agricultural", "English", "Mathematics"],
   "zoology": ["Biology", "Chemistry", "English", "Mathematics", "Geography", "Physics"],
   "medicine": ["Biology", "Chemistry", "English", "Mathematics", "Physics"],
   "law": ["English", "Literature", "Government", "History", "CRK/IRK"],
   "engineering": ["Mathematics", "Physics", "Chemistry", "English", "Further Mathematics"],
   "architecture": ["Mathematics", "Physics", "Chemistry", "English", "Technical Drawing"],
   "business administration": ["Mathematics", "Economics", "Accounting", "English", "Commerce"],
   "psychology": ["Biology", "English", "Mathematics", "Sociology", "Chemistry"],
   
}



def course_requirements():
    course_name = input("Enter the Course name you will love to go for and  get its requirements:\n ").strip().lower()
    jamb_score = input("Enter your JAMB score: \n ").strip()
    requirements = courses.get(course_name)
    if requirements:
        requirements_and_score = requirements + [f"JAMB Score: {jamb_score}"] 
        print(f"\nThe requirements for {course_name.title()} are:")
        for req in requirements_and_score:
            print(f"- {req}")
    else:
        print("Course not found. Please check the course name and try again.")

course_requirements()
