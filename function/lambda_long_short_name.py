names = ["Prasanna", "Ram", "Alexander", "John", "Venkatesh"]
short_long= lambda a : "Short name" if len(a)<=5 else "Long name"
for i in names:
    result = (short_long(i))
    print(i, result)