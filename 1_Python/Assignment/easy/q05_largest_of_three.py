# ============================================================
# Question 05 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept three integers and print the largest value.
#
# Input:
# 12
# 45
# 9
#
# Output:
# Largest: 45
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def largest_of_three(a, b, c):
    # Return the largest of the three numbers.
    # pass
    if a>b and a>c :
        return a
    elif b>a and b>c:
        return b
    else :
        return c
class Main:
    def run(self):
        # Accept three integers, call largest_of_three, print the result.
        # pass
        # self.a=a
        # self.b=b
        # self.c=c
        a=int(input("Enter value of a:"))
        b=int(input("Enter value of b:"))
        c=int(input("Enter value of c:"))

        print(f"Largest: {largest_of_three(a, b, c)}")

        # print(f"Largest: {largest_of_three(self.a, self.b, self.c)}")
        


if __name__ == "__main__":
    Main().run()
