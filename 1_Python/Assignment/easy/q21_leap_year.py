# ============================================================
# Question 21 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept a year and print Leap year if it is a leap year, otherwise print Not a leap year. A year is a leap year if it is divisible by 400, or divisible by 4 and not by 100.
#
# Input:
# 2024
#
# Output:
# Leap year
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_leap_year(year):
    # Return True if year is a leap year, otherwise False.
    # 366 = leap , 365
    # pass
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False
    
class Main:
    def run(self):
        # Accept a year, call is_leap_year, print the result.
        # pass
        year = int(input("Enter a year: "))
        print(is_leap_year(year))



if __name__ == "__main__":
    Main().run()
