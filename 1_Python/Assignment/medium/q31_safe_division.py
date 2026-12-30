# ============================================================
# Question 31 | Medium
# Topic: Exception handling
# ============================================================
#
# Question:
# Accept two numbers and print their division result. Handle invalid numeric input with ValueError and division by zero with ZeroDivisionError. Always print Program completed at the end.
#
# Input:
# 100
# 0
#
# Output:
# Cannot divide by zero
# Program completed
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def safe_divide(a, b):
    # Return a / b.
    return a/b
    pass


class Main:
    def run(self):
        # Accept two numbers, call safe_divide, handle errors, always print Program completed.
        # pass
        try:
            a = int(input("Enter value a: "))
            b = int(input("Enter value of b: "))
            result = safe_divide(a, b)
            print(result)
        except ValueError:
            print("Invalid input!")
        except ZeroDivisionError:
            print("Cannot divide by zero")
        finally:
            print("Program completed.")


if __name__ == "__main__":
    Main().run()
