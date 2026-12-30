#  class 
class Student:

    def __init__(self, name , age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}, My age is {self.age}")

# single student 
student1 = Student("Rahul", 21)
student1.introduce()

# 1. Create a list of Student objects
students = [
    Student("Rahul", 21),
    Student("Priya", 20),
    Student("Amit", 22),
]

# 2. Loop through the list and call introduce() on each student
for i in students:
    i.introduce()

         