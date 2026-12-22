def display_details(**details):
    for key, value in details.items():
        print(key, value)

display_details(name="Arun", age=25, city="Chennai")
display_details(name="Priya", profession="Developer")