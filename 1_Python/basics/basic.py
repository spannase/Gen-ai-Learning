# function > scopes

x="global"
def outer():
    x="enclosing"

    def inner():
        x= "local"
        print(x)

    inner()
    print(x)

outer()
print(x)
#  output
# local
# enclosing
# global
########################

# exceptional handling 

try:
    # age = int(input("Enter age: "))
    # print('your age is: ', age)
    number = int(input("enter the number: "))
    result = 100/number

except ValueError: 
    # print("""Please enter the valid number""")
    print("Invalid input")

except ZeroDivisionError:
    print("cannot devided by zero")

else:
    print(f"Result: {result}")

finally:
    print("Program completed ")