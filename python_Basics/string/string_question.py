# alphabet in string
s = input("enter the string")
c = 0
for ch in s:
    if ch.isalpha():
        c = c + 1
print(c)
# count uppercase and lowercase character and digit
s = input("enter the string")
lc = 0
uc = 0
n = 0
for ch in s:
    if ch.isupper():
        uc = uc + 1
    elif ch.isdigit():
        n = n + 1
    elif ch.islower():
        lc = lc + 1
    else:
        print("empty")
print(f"uppercase character is {uc} , lower case character is {lc} and numers is {n}")
