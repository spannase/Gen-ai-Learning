# ============================================================
# Question 15 | Easy
# Topic: Loops
# ============================================================
#
# Question:
# Accept a non-negative integer n and print n factorial. Factorial of 0 is 1.
#
# Input:
# 5
#
# Output:
# 120
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def factorial(n):
    # Return n factorial.
    pass
    result = 1
    for i in range(1, n + 1):
        result = i* result
    return result



class Main:
    def run(self):
        # Accept n, call factorial, print the result.
        # pass

        n = print(int(input("Enter value: ")))

        print(factorial(n))


if __name__ == "__main__":
    Main().run()
