import math

def calculator(var1, operator: str, var2):
    if operator == "-":
        return f"{subtract(var1, var2)}"
    elif operator == "+":
        return f"{add(var1, var2)}"
    elif operator == "*":
        return f"{multiply(var1, var2)}"
    elif operator == "/":
        return f"{divide(var1, var2)}"
    elif operator == "sqrt":
        return f"{square_root(var1)}"

def subtract(var1, var2):
    return var1 - var2

def add(var1, var2):
    return var1 + var2

def multiply(var1, var2):
    return var1 * var2

def divide(var1, var2):
    return var1 / var2

def square_root(var1):
    return math.sqrt(var1)