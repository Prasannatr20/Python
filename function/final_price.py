price = float(input("Enter price: "))
discount = float(input("Enter discount percentage: "))

def calculate_price(price, dis=10):
    disc_amnt= (price*dis)/100
    return price - disc_amnt

final_price = calculate_price(price)
print(final_price)