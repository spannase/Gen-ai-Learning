# ============================================================
# Question 02 | Easy
# Topic: Input and arithmetic
# ============================================================
#
# Question:
# Accept two integers from the user and print their sum.
#
# Input:
# 10
# 20
#
# Output:
# Sum: 30
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def add_numbers(a, b):
    # Return the sum of a and b.

    print(f"Sum: {a+b}")
    # pass


class Main:
    def run(self, a, b):
        # Accept two integers, call add_numbers, print the result.
        # pass
        self.a=a
        self.b=b

        add_numbers(self.a, self.b)

if __name__ == "__main__":
    Main().run(10, 20)
