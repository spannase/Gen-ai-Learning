# ============================================================
# Question 34 | Medium
# Topic: JSON
# ============================================================
#
# Question:
# Create a student dictionary with name Rahul and age 21. Convert it to a JSON string and print the JSON string. Then convert the JSON string back to a dictionary and print the name.
#
# Input:
# No input required.
#
# Output:
# {"name": "Rahul", "age": 21}
# Rahul
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================
import json
def student_to_json(student):
    # Convert the dictionary to a JSON string and return it.
    json_data = json.dumps(student)
    return json_data
    pass


def json_to_student(json_data):
    # Convert the JSON string back to a dictionary and return it.
    student_dictionary=json.loads(json_data)
    return student_dictionary
    pass


class Main:
    def run(self):
        # Create the student dict, print the JSON string, then print the name.

        student_info={}
        name = str(input("Enter name: "))
        age = int(input("Enter age: "))
        student_info["name"] = name
        student_info["age"] = age

        json_data = student_to_json(student_info)
        print(json_data)

        student_dict = json_to_student(json_data)
        print(student_dict["name"])
        pass

if __name__ == "__main__":
    Main().run()
