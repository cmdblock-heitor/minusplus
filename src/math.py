# Every mathematic functions will be here 

########################
# ARITHMETIC FUNCTIONS #
########################

def sum(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: Cannot divide by zero! Try using another number"
    else:
        return a / b

def power(a, b):
    return a ** b

def sqrt(a):
    if a < 0:
        return None, ("Error: Cannot calculate the square root of negative numbers! Try using anything but negative numbers.")
    elif a == 0:
        return 0
    else:
        return a ** 0.5