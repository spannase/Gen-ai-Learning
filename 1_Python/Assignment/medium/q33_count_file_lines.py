# ============================================================
# Question 33 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named sample.txt with exactly these three lines: Python, GenAI, Assignment. Then read the file and print the number of lines.
#
# Input:
# No input required.
#
# Output:
# Lines: 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_sample_file(path):
    # Create sample.txt with the three required lines.
    text ="Python\nGenAI\nAssignment"
    with open(path, "w") as file:
        return file.write(text)
    pass


def count_file_lines(path):
    # Return the number of lines in the file.
    with open(path, "r") as file:
        return len(file.readlines())
    pass


class Main:
    def run(self):
        # Create sample.txt, call count_file_lines, print the result.
        path = "sample.txt"
        
        write_sample_file(path)

        print(count_file_lines(path))     
        pass


if __name__ == "__main__":
    Main().run()
