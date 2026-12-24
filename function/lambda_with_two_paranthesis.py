numbers = [10, 20, 30, 40, 50]

mult = lambda number,multiplier : number *multiplier

for i in numbers:
    three = mult(i,3)
    print(i, three)
    five = mult(i, 5)
    print(i, five)
