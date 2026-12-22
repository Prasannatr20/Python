print("Valid operators")
print("add - Addition")
print("subtract - Subtraction")
print("multiply - Multiplication")
print("divide - Division")

fn = float(input("Enter first number "))
sn = float(input("Enter second number "))
operator = input("Enter an operation ")

def calculator(fn, sn, operator):
    if operator=="add":
        return fn + sn
    elif operator=="subtract":
        return fn-sn
    elif operator=="multiply":
        return fn*sn
    elif operator=="divide":
        if sn==0:
            return "Cannot divide by zero"
        return fn/sn
    else:
        return "Enter a valid operator"

result = calculator(fn, sn, operator)
print(result)