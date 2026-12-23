def employee_details(name, *skills, **details):
    print(name)
    print(skills)
    for key, value in details.items():
        print(key, value)

employee_details(
    "Arun",
    "Python", "SQL", "FastAPI",
    age=25,
    city="Chennai",
    experience="2 years"
)