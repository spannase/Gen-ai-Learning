# ============================================================
# Question 22 | Easy
# Topic: Lists
# ============================================================
#
# Question:
# Accept five student names, store them in a list, and print the list.
#
# Input:
# Rahul
# Samay
# Amit
# Karan
# Tanmay
#
# Output:
# ['Rahul', 'Samay', 'Amit', 'Karan', 'Tanmay']
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def build_student_list(names):
    # Return a list of student names.
    # pass
    return names


class Main:
    def run(self):
        # Accept five names, call build_student_list, print the list.
        pass
        student_list =[]
        for _ in range(5):
            student = input("Enter student name: ")

            student_list.append(student)

        print(build_student_list(student_list))
        
if __name__ == "__main__":
    Main().run()
