def greet():
    print('Hola!!')


my_function = greet # assigning decorator function
my_function = greet() # assigning function

my_function()


def wrapper():
    print("before functio excuation")
    greet()
    print("after function eceucation")

wrapper()

# def greet