number = [3, 8, 11, 14, 20, 25]
squares = list(map(lambda number: number*number, number))

print(squares)


even = list(filter(lambda number: number %2==0, number))
print(even)