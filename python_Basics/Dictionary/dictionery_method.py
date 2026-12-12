d1={1:10,2:20,3:30}
d2={4:40,5:50,6:60}
d1.update(d2)
print(d1)

d1.clear()#clear the dic
print(d1)

d1.pop(1)#delete according to key
print(d1)

d1.popitem()#remover last element
print(d1)

del (d1)#gives the error
print(d1)