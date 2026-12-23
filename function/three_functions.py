# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def calculator(a,b, operation):
#     if operation=="add":
#         return add(a,b)
#     elif operation=="sub":
#         return sub(a,b)
# print(calculator(20,10,"add"))


def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def calculator(a,b, operation):
    return operation(a,b)
print(calculator(2,4, add))
print(calculator(12,8, sub))