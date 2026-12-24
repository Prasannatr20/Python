products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500}
]

a = lambda price : "Expensive" if price>= 10000 else "Affordable"

for item in products:
    name = item["name"]
    price = item["price"]
    result = a(price)
    print(name, result)