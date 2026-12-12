a=int(input("enter the 1 number"))
b=int(input("enter the 2 number"))
try:
 print(a/b)
except:#if b=0
 print("invalid input")
finally:
 print("always get executed")


 