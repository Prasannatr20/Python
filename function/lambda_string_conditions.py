users = [
    ("Ravi", "ravi@gmail.com"),
    ("Arun", "arun@yahoo.com"),
    ("Kumar", "kumar@gmail.com"),
    ("John", "john@outlook.com")
]

a = lambda mail : "Gmail" if mail=="gmail.com" else "Yahoo" if mail=="yahoo.com" else "Other"

for name, user_mail in users:
    domain = user_mail[user_mail.rfind('@')+1:]
    result = a(domain)
    print(name, result)