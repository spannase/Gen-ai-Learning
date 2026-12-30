# ============================================================
# Question 14 | Easy
# Topic: Loops and conditions
# ============================================================
#
# Question:
# Print all even numbers from 1 to 20, one number per line.
#
# Input:
# No input required.
#
# Output:
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def print_even_numbers():
    # Print even numbers from 1 to 20, one per line.
    pass
    number = int(input("Enter number:"))
    for n in range(1, number+1):
        if n%2== 0:
            print(n)


class Main:
    def run(self):
        # Call print_even_numbers.
        pass
    print_even_numbers()


if __name__ == "__main__":
    Main().run()
