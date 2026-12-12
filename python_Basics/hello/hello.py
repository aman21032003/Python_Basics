T=int(input("enter total"))
l=int(input("enter the loss"))
w=int(input("enter the win"))
t=T-(l+w)
print("total tie is ",t)
p=4*w+2*t
print("total point is ",p)