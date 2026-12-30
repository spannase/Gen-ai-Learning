## import complete module
# import math_operation  
# print(math_operation.add(10, 20))
# print(math_operation.multiply(10, 20))

## import spacific function
# 1.from math_operation import add, multiply
# print(add(10, 20))
# print(multiply(10, 20))

## import with an alias --> from math_operation as mo 



# import from other folder 
# from basics.xyz import math_operation

# run from py folder give parant folder scope eg:  python -m moduleLearning.main
from basics.Hello import multiply

# print(math_operation.add(10, 20))
# print(math_operation.multiply(10, 20))
print(multiply(2, 4))


