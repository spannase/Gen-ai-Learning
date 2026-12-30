 # ============================================================
# Question 32 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named notes.txt in the same folder as this script. Write the line Learning Python into it, then read the file and print its contents.
#
# Input:
# No input required.
#
# Output:
# Learning Python
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_notes(path, text):
    # Write text into the file at path.
    with open(path, "w") as file:
        return file.write(text)
    pass


def read_notes(path):
    # Read and return the file contents.
   
    with open(path, "r") as file:

        contents = file.read()
        return contents
    # pass


class Main:
    def run(self):
        # Write Learning Python to notes.txt, then read and print it.

            path = "notes.txt"

            write_notes(path, "Learning Python")

            content = read_notes(path)
            print(content)

        # pass


if __name__ == "__main__":
    Main().run()
