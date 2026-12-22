def calculate_total(*numbers):
    total=0
    for i in numbers:
        total+=i
    return total

print(calculate_total(10, 20))
print(calculate_total(10, 20, 30, 40))
print(calculate_total(5, 15, 25, 35, 45, 55))