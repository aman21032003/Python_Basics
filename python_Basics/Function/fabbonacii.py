n = int(input("enter the lenght of series"))
print(0)
print(1)
a = 0
b = 1
for i in range(n + 1):
    c = a + b
    b = c
    a = b
    print(c)
