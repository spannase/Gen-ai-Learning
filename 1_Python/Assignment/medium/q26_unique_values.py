# ============================================================
# Question 26 | Medium
# Topic: Lists and sets
# ============================================================
#
# Question:
# Accept a line of space-separated integers. Remove duplicates while keeping the first occurrence of each value, then print the unique values as a list of integers.
#
# Input:
# 10 20 10 30 20
#
# Output:
# [10, 20, 30]
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def unique_values(numbers):
    # Return unique values, keeping the first occurrence of each number.
    res=[]
    for n in numbers:
        if n not in res:
            res.append(n)

    return res
    pass


class Main:
    def run(self):
        # Accept space-separated integers, call unique_values, print the list.

        inputValue = input("Enter Integers: ")
        try:
            numbers = list(map(int, inputValue.split()))
        except ValueError:
            if "," in inputValue:
                return print("Please give input with space-separated integers only")
            else :
                return print("Invalid input")


        return print(unique_values(numbers))
        pass


if __name__ == "__main__":
    Main().run()
