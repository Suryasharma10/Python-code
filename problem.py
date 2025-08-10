#write a function to find a ascii value
def ascii_value(a):
    print(ord(a))
ascii_value("a")
ascii_value("z")

#write a function to reverse the list
def reverse(l):
    print(l[::-1])
reverse([2,3,1,4,6,2,8]) 

#make pair of lists using function
def pair(list1,list2):
    x=len(list1)
    y=len(list2)
    if x==y:
     paired=[(list1[i],list2[i]) for i in range(0,x)]
     return paired

print(pair([1,2,3,4,5],[6,7,8,9,10]))   

# make a function to check list is in the form of even odd or not

def alternate(list):
   if(list)==[]:
      return True
   elif(list)==1:
      if list[0]%2==0:
          return True
      return False
   
   elif list[0]%2==0:
      for i in range(len(list)-1):
         if(list[i]%2==list[i+1]%2):
            return False
         return True
   else:
        return False
   
print(alternate([2,3,4,5,6,7]))
print(alternate([7]))
print(alternate([4]))
print(alternate([]))