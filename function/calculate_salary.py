def calculate_salary(basic_salary, bonus=0, deductions=0):
    final_sal= basic_salary+bonus-deductions
    return final_sal

print(calculate_salary(30000))
print(calculate_salary(30000, 5000))
print(calculate_salary(30000, 5000, 2000))
print(calculate_salary(basic_salary=30000, deductions=3000, bonus=4000))