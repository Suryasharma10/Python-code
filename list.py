list=["akiwx"]
print(type(list))
print(list)
name1=str(input())
name2=str(input())
name3=str(input())
list.append(name1)
list.append(name2)
list.append(name3)
print(list)
list.sort()
print(list)
list.reverse()
print(list)

#check a list is palindrome or not e.g= (racecar),(1221),(mom);
list=[1,2,3,4,5,5,2,1]
copylist=list.copy()
copylist.reverse()
if(copylist == list):
    print("list is a palindrome")
else:
    print("not a palindrome")

#count and arrange alphabet
list=["c","d","a","a","b","b","a"]
print(type(list))
print(list.count("a"))
print(list)
str=str(input())
list.append(str)
list.sort()
print(list)
