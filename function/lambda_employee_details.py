employees = [
    ("Ravi", 25000),
    ("Arun", 45000),
    ("Kumar", 60000),
    ("John", 15000)
]
details = lambda name, sal : "High Salary" if sal>=50000 else "Medium salary" if sal>=25000 else "Low Salary"
for name, salary in employees:
    result = details(name, salary)
    print(name, salary, result)