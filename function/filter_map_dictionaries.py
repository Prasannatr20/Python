students = [
    {"name": "Arun", "marks": 85},
    {"name": "Priya", "marks": 62},
    {"name": "Kumar", "marks": 91},
    {"name": "Divya", "marks": 74}
]
marks= list(filter(lambda m: m>=75, ))

for student in students:
    name = student["name"]
    marks= student["mark"]
    print(name, marks)