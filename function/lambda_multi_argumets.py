orders = [
    ("Laptop", 50000, 2),
    ("Mouse", 500, 5),
    ("Keyboard", 1500, 3)
]

total_price = lambda price, quantity : price*quantity

for item, price, quantity in orders:
    result= total_price(price, quantity)
    print(item, price, result)