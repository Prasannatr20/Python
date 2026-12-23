calculate_discount = lambda price,discount=10 : price-(price*discount)/100
print(calculate_discount(1000))
print(calculate_discount(1000,20))