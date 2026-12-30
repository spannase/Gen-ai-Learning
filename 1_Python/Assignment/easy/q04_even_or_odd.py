# ============================================================
# Question 04 | Easy
# Topic: if-else
# ============================================================
#
# Question:
# Accept an integer and print whether it is even or odd.
#
# Input:
# 7
#
# Output:
# 7 is odd
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def even_or_odd(n):
    # Return "even" or "odd".
    # pass
    
    if n%2==0:
        # print(f"{n} is even")
        return "Even"
    
    else:
       #print(f"{n} is odd")
       return "Odd"

    
    
    
class Main:
    def run(self, value):
        # Accept an integer, call even_or_odd, print the result.
        # pass
        self.value= value

        res=even_or_odd(self.value)
        print(f"{self.value} is {res}")


if __name__ == "__main__":
    try:
       Main().run(int(input("Enter the value: ")))

    except ValueError: 
       print("Invalid input")


