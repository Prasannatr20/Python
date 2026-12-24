numbers= [12, 45, 60, 75, 90, 105, 120]

mark = lambda marks : "Pass" if marks>=60 else "Fail"

for i in numbers:
    result = mark(i)
    print(i, result)