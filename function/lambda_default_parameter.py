total_price = lambda price, tax =18: price+(price*tax)/100
print(total_price(1000))
print(total_price(2000, 5))
print(total_price(500, 12))