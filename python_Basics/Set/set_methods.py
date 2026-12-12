s1={1,2,3,4,5,6}
s2={1,2,3,4,5,6,7,8,9,10}
print(s1.isdisjoint(s2))
print(s1.issuperset(s2))
print(s1.issubset(s2))
#set normal methods
s={1,2,3,4,5,10,"aman"}
if "aman" in s:
  print("yes")

s.add(10)#not repet the element
print(s)
s.remove(10)#if element is not giver error
print(s)
s.discard(10)#not give if element is not present
print(s)
print(s.pop())#not fixed which element get poped

s.clear()#cleas element of a set
print(s)

s={1,2}
del(s)
print(s)#gives error becouse s is get deleted