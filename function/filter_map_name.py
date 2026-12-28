names = ["Ram", "Alexander", "Joe", "Prasanna", "Ana"]

long= list(filter(lambda names: len(names)>4 , names))
uppercase= list(map(lambda names: names.upper(), names))

print(long)
print(uppercase)