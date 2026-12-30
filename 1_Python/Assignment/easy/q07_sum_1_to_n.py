# ============================================================
# Question 07 | Easy
# Topic: Loops
# ============================================================
#
# Question:
# Accept an integer n and print the sum of all numbers from 1 to n.
#
# Input:
# 5
#
# Output:
# Sum: 15
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def sum_1_to_n(n):
    # Return the sum of numbers from 1 to n.
    pass
    sum=int(0)
    for i in range(1, n+1):
        sum=sum+i
        
    print("sum:", sum)


class Main:
    def run(self):
        # Accept n, call sum_1_to_n, print the result.
        # pass
        sum_1_to_n(int(input("Enter the number: ")))

if __name__ == "__main__":
    Main().run()
