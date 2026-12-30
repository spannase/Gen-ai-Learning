# ============================================================
# Question 29 | Medium
# Topic: List comprehension
# ============================================================
#
# Question:
# Given numbers = [1, 2, 3, 4, 5, 6], use a list comprehension to create a list of squares of the even numbers. Print the new list.
#
# Input:
# No input required.
# Use: numbers = [1, 2, 3, 4, 5, 6]
#
# Output:
# [4, 16, 36]
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_squares(numbers):
    # Return squares of the even numbers using a list comprehension.
  

    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n*n)
    return result
    # return [n * n for n in numbers if n % 2 == 0]


    # pass


class Main:
    def run(self):
        # Use numbers = [1, 2, 3, 4, 5, 6], call even_squares, print the list.
        numbers = [1, 2, 3, 4, 5, 6]

        return print(even_squares(numbers))
        pass


if __name__ == "__main__":
    Main().run()
