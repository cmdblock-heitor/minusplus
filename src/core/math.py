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
    division_choice = str(input())
    print("Do you wish to calculate the quotient or the remainder of AB?\n"
    "1: Quotient\n"
    "2: Remainder\n")

    if division_choice not in ["1", "2"]:
        print("Error: Choose 1 or 2!")

    else:
        if division_choice == "1":
            if b == 0:
                return "Error: Cannot calculate quotient by zero! Try using another number"
            else:
                return a / b
        else: 
            if b == 0:
                return "Error: Cannot calculate remainder by zero! Try using another number"
            else:
                return a % b

def power(a, b):
    return a ** b

def sqrt(a):
    if a < 0:
        return None, ("Error: Cannot calculate the square root of negative numbers! Try using anything but negative numbers.")
    elif a == 0:
        return 0
    else:
        return a ** 0.5

def abs_value(a):
    if a < 0:
        return -a 
    else:
        return a

def factorial(n):
    factorial = 1
    if n < 0:
        return "Error: There is no factorial for negative numbers!" 
    else:
        for i in range(1, n + 1):
            factorial *= i
    return factorial