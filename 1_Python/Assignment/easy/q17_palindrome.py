# ============================================================
# Question 17 | Easy
# Topic: Strings and conditions
# ============================================================
#
# Question:
# Accept a word and print Palindrome if it reads the same forwards and backwards. Otherwise print Not a palindrome. Comparison is case-sensitive.
#
# Input:
# madam
#
# Output:
# Palindrome
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_palindrome(word):
    # Return True if word is a palindrome, otherwise False.
    pass
    result = "".join(reversed(word)) 
    if result == word :
        return "Palindrome"
    return False


class Main:
    def run(self):
        # Accept a word, call is_palindrome, print the result.
        # pass
        text = input("Enter string: ")
        print(is_palindrome(text))


if __name__ == "__main__":
    Main().run()
