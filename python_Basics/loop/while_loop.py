#n to 1 
n=int(input('enter a number'))
while n>=1:
    print(n)
    n-=1
#product of 1 to 10   
i=1
sum=1
while i<=10:
    sum=sum*i
    i+=1
print(sum)   
#number divisibel by 7 inbetween 1 to 100 
i=1
c=0
while i<=100:
    if i%7==0:
        c=c+1
    i+=1    
print(c)  
#sumof num between 20 to 50 divisible by 4
i=20
c=0
while i<=50:
    if i%4==0:
        c=c+i
    i+=1    
print(c) 
#factorial
n=int(input('enter'))
k=1   
while n>=1 :
    k=k*(n)
    n-=1
print(k)    