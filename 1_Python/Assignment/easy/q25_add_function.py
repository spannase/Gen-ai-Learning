# ============================================================
# Question 25 | Easy
# Topic: Functions
# ============================================================
#
# Question:
# Write a function add(a, b) that returns the sum of two numbers. Accept two integers, call the function, and print the result.
#
# Input:
# 10
# 20
#
# Output:
# 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add(a, b):
    # Return the sum of a and b.
    # pass
    return a+b


class Main:
    def run(self):
        # Accept two integers, call add, print the result.
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            print(add(a, b))
        except ValueError:
            print("Invalid value")


if __name__ == "__main__":
    Main().run()
