# import os
# print(os.path.exists("notes.txt")) #  o/p => true // check the path


# creating a file => ## this create a file notes.txt in current working directory 
with open("notes.txt", "w+") as file:
    
    file.write("Learning python 5")

    content = file.read()
    print(content)
