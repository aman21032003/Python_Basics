l = [i for i in range(1, 20)]
print(l)
l = ["even" if i % 2 == 0 else "odd" for i in range(1, 20)]
print(l)
l = [i for i in range(1, 20) if i % 2 == 0]
print(l)
l = [i for i in range(1, 20) if i % 2 == 0 and i % 3 == 0]
print(l)
