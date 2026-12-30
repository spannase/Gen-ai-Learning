# ============================================================
# Question 20 | Easy
# Topic: Arithmetic
# ============================================================
#
# Question:
# Accept the length and width of a rectangle and print its area.
#
# Input:
# 5
# 4
#
# Output:
# Area: 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def rectangle_area(length, width):
    # Return the area of the rectangle.
    # pass
    area = length*width
    return area

class Main:
    def run(self):
        # Accept length and width, call rectangle_area, print the result.

        try:
            length= int(input("Enter value of length: "))
            width = int(input("Enter value of width: "))
            result = rectangle_area(length, width)
            print(result)
        except ValueError:
            print("Enter valid numeric value ")
        pass


if __name__ == "__main__":
    Main().run()
