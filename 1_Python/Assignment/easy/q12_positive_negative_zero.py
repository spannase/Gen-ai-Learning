# ============================================================
# Question 12 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept an integer and print whether it is Positive, Negative, or Zero.
#
# Input:
# -3
#
# Output:
# Negative
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def classify_number(n):
    # Return Positive, Negative, or Zero.
    # pass
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"


class Main:
    def run(self):
        # Accept an integer, call classify_number, print the result.
        # pass
        try:
            result = classify_number(int(input("Enter an value: ")))
            print(result)
        except ValueError:
            print("Please enter a valid number")

if __name__ == "__main__":
    Main().run()
