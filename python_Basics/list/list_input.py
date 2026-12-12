#method 1
n= int(input("enter the list size"))
list=[]
for i in range(n):
    x=input('enter the list')
    list.append(x) 
print(list) 

# method 2
numbers=list(map(int,input("enter element").split()))   
print(numbers)

    