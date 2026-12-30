# ============================================================
# Question 30 | Medium
# Topic: Lists of dictionaries
# ============================================================
#
# Question:
# Given a list of student dictionaries, sort them by marks from highest to lowest and print each name with marks.
#
# Input:
# No input required.
# Use:
# students = [
#   {"name": "Rahul", "marks": 78},
#   {"name": "Amit", "marks": 91},
#   {"name": "Karan", "marks": 85},
# ]
#
# Output:
# Amit: 91
# Karan: 85
# Rahul: 78
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def sort_students_by_marks(students):
    # Return students sorted by marks from highest to lowest.
    # pass
    return sorted(students, key=lambda x: x["marks"], reverse=True)



    return

class Main:
    def run(self):
        # Create the given student list, call sort_students_by_marks, print the result.
        students = [
            {"name": "Rahul", "marks": 78},
            {"name": "Amit", "marks": 91},
            {"name": "Karan", "marks": 85},
        ]
        list = sort_students_by_marks(students)

        for n in list:
            print(f"{n["name"]} : {n["marks"]}")

if __name__ == "__main__":
    Main().run()
