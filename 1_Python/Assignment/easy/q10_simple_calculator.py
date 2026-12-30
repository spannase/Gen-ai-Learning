# ============================================================
# Question 10 | Easy
# Topic: Operators and conditions
# ============================================================
#
# Question:
# Accept two numbers and an operator (+, -, *, /). Print the result of the operation.
#
# Input:
# 10
# 4
# *
#
# Output:
# 40
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def calculate(a, b, operator):

    # Return the result of a operator b.

    result = 0
    try:
        if operator == '+':
            result = a+b
        elif operator =='-':
            result = a-b
        elif operator =="*":
            result = a*b
        elif operator =='/':
            return a/b
        else:
            return "invalid operator"


    except ValueError:
        print('Please Enter valid number ')
    except ZeroDivisionError:
        print("can not division by 0")
    finally :
        print(result)

class Main:
    def run(self):
        # Accept two numbers and an operator, call calculate, print the result.
        # pass
        first_value = int(input("Enter first number: "))
        second_value = int(input("Enter second number: "))
        operator = input("Enter operator: ")

        calculate(first_value, second_value, operator)


if __name__ == "__main__":
    Main().run()
