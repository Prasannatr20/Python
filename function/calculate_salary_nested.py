def calculate_salary(basic_salary):
    def calculate_bonus():
        return (basic_salary*10)/100
    bonus = calculate_bonus()
    return basic_salary+bonus
print(calculate_salary(50000))