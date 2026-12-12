# list
l = [2, 5, 2, 2, 8, 12, 6, 58, 93, 25, 62, 556, 555]
print(12 in l)  # true
print(l)
print(len(l))
print(max(l))
print(min(l))
print(sum(l))
l.sort()
print(l)
# reverse
l.revers()
print(l)
# resre_sort
l.sort(reverse=True)
print(l)
# reverse
l.reverse()
print(l)
# index finding of a element
print(l.index(2))
# counting element repetation
print(l.count(2))
# adding a element
l.append(9)
print(l)
# insrting a element at any index
l.insert(4, 1000)
print(l)
l.pop()
print(l)
l.pop(0)  # del l[0]
print(l)
l.remove(62)
print(l)
# l.clear  (use to clear the list)
# merging or extending a list
l = [1, 2, 3, 4, 5]
m = [6, 7, 8, 9, 10]
l.extend(m)
print(l)
# l=m  point at same address in memmory
m = l.copy()  # point at different address in memmory
print(m)
