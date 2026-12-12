# map
def cube(x):
    return x * x * x


print(cube(10))
l = [1, 2, 3, 4, 5]
m = list(map(cube, l))
print(m)
