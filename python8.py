n=[1,2,3,4,5,6,7,8,9]
#new=n[::-1][:-1]
t=len(n)-1
x=n[::-1]
for i in range(t):
#print(new)
    print(x[i],end=" ")
print("\n")
print(n[2:t])
print("\n")
for i in n:
    if i%2==0:
     print(n[i],end="")
print("\n")
w=[1,2,3,4,5,6,7,8,9]
y=int(len(w)/2)
print(w[y::])

s=[1,2,3,4,5,6,7,8,9]
new=s[::-1]
y=int(len(s)/2)
print(y)
n2=new[y::]
n1=s[y+1::]
n2.extend(n1)
print(n2)

k=[1,2,3,4,5,6,7,8,9]
for i in range(len(k)):
    new =k[i]%2
    print(new,end="")