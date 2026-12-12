a = "aman"
b = " gupta"
for i in a:
    print(i)
print(a + b)
print(a * 3)
print(a == b)
print(a != b)
print(a > b)  # ascii value is checked
k = "a"
print(ord(k))  # gives ascii value
print(a[1:3])  # slicing
# cheak palindrom
l = input("enter the string")
if l == l[::-1]:
    print("palindrom")
else:
    print("no")
