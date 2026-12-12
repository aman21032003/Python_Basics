a = "aman guPta 123"
k = a.title()
print(k)
k = a.capitalize()
print(k)
k = a.upper()
print(k)
k = a.lower()
print(k)
k = a.swapcase()
print(k)
k = a.isupper()
print(k)
k = a.islower()
print(k)
k = a.isalpha()  # only alphabets
print(k)
k = a.isalnum()  # only alphabet or number
print(k)
k = a.isdigit()  # only digit
print(k)
k = a.isspace()  # only space
print(k)


# methods advance
str = "hello world python is good     "
c = str.count("h")
print(c)
c = str.count("th")
print(c)
s = str.startswith("h")
print(s)
s = str.endswith("good")
print(s)
s = str.index("good")  # gives error if item is not present
print(s)
s = str.find("good")  # gives -1 if item is not present
print(s)
s = str.replace("o", "O")  # gives new string
print(s)
s = str.strip()  # removes extra spaces
print(s)
