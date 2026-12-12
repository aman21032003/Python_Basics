s={1,2,3,"aman"}
print(s)
print(type(s))
for i in s :
    print(i)
#union  (not updates the set)
s1={1,2,3,4,5}
s2={6,5,7,8,9,10,"aman"}
print(s1.union(s2))
print(s1,s2)
#update (update the set and gives none isliye seprate print kro)
s1.update(s2)
print(s1,s2)
print(s1.intersection(s2))
#gives elemt of s1 which is not in s2
print(s1.difference(s2))


    