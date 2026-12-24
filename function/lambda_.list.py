numbers =[10, 25, 30, 45, 50, 65]
check_numbers = lambda number : "Even" if number%2==0 else "Odd"

for number in numbers:
    result= check_numbers(number)
    print(number, result)