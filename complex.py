l=[1,2,3,4,7,8,9.7,3]

l.append(11)
print(l)

max_value=max(l)
print(max_value)

min_value=min(l)
print(min_value)

l.reverse()
print(l)

l.sort()
print(l)
 
l.remove(3)
print(l)

l.sort(reverse=True)
print(l)

l.clear()
l.insert(0,"apple")
l.insert(1,"banana")
print(l)
l.pop()
print(l)

l2=[2,3,5,11,7]
l.extend(l2)
print(l)
l.pop(3)
print(l)
l3=[3,2,71,2]
l.extend(l3)
print(l.count(3))
print(l)

import copy

a=[[1,2,3],[4,5,6]]
print(a)
b=copy.copy(a)
c=copy.deepcopy(a)
a[1][0]=66
print(a)
print(b)
print(c)