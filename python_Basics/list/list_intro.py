# list
l=[1,2,3,4,5,'aman','gupta']
for i in l:
    print(i)
print(len(l))
if 2 in l:
    print("y") 
print(l[1:6])  
#list comprihence
n=int(input("enter number for table ")) 
list=[i*n for i in range (11)]
print(list)
