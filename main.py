# Python Starter Project
# A simple calculator to get back into Python

import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def trig(func, degrees):
    radians = math.radians(degrees)
    if func == "sin":
        return math.sin(radians)
    elif func == "cos":
        return math.cos(radians)
    elif func == "tan":
        if degrees % 180 == 90:
            return "Error: tan is undefined at this angle"
        return math.tan(radians)

def main():
    print("=== Simple Calculator ===")
    print("Operations: add, subtract, multiply, divide, sin, cos, tan")
    print()

    operation = input("Enter operation: ").strip().lower()

    if operation in ("sin", "cos", "tan"):
        angle = float(input("Enter angle in degrees: "))
        result = trig(operation, angle)
    else:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if operation == "add":
            result = add(a, b)
        elif operation == "subtract":
            result = subtract(a, b)
        elif operation == "multiply":
            result = multiply(a, b)
        elif operation == "divide":
            result = divide(a, b)
        else:
            result = "Unknown operation"

    if isinstance(result, (int, float)):
        print(f"\nCalculated: {result}")
        print("Apply inverse? Options: additive, multiplicative, none")
        inverse = input("Enter inverse (or press Enter to skip): ").strip().lower()

        if inverse == "additive":
            result = -result
        elif inverse == "multiplicative":
            if result == 0:
                result = "Error: Cannot take multiplicative inverse of 0"
            else:
                result = 1 / result

    print(f"\nResult: {result}")

if __name__ == "__main__":
    main()
