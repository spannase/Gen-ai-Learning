# ============================================================
# Question 19 | Easy
# Topic: Variables
# ============================================================
#
# Question:
# Accept two integers into variables a and b, swap their values, and print the swapped values.
#
# Input:
# 3
# 8
#
# Output:
# a = 8
# b = 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def swap_numbers(a, b):
    # Return the swapped values.
    # pass
    temp = a
    a=b
    b=temp
    return f"a = {a} \nb = {b}"



class Main:
    def run(self):
        # Accept two integers, call swap_numbers, print the swapped values.
        pass
        a = int(input("Enter value of a: "))
        b= int(input("Enter value of b: "))

        result = swap_numbers(a, b)
        print(result)

if __name__ == "__main__":
    Main().run()
