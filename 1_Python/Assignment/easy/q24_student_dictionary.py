# ============================================================
# Question 24 | Easy
# Topic: Dictionaries
# ============================================================
#
# Question:
# Create a dictionary for a student with keys name and marks. Print both values. Then update marks to 91 and print the updated marks.
#
# Input:
# No input required.
# Use:
#   name = "Rahul"
#   marks = 88
#
# Output:
# Name: Rahul
# Marks: 88
# Updated marks: 91
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def create_student(name, marks):
    # Return a student dictionary.
    return {
        "name": name,
        "marks": marks
        }
    


def update_marks(student, marks):
    # Update the marks in the student dictionary and return it.
    student['marks'] = marks
    return student
    pass
    




class Main:
    def run(self):
        # Create the student, print values, update marks, print updated marks.
        name = 'Rahul'
        marks = '88'

        obj=create_student(name, marks)

        print(f"Name = {obj['name']}")
        print(f"Marks = {obj['marks']}")

        new_marks=91
        update_marks(obj, new_marks)
        print(f"Updated Marks = {obj['marks']}")


if __name__ == "__main__":
    Main().run()
