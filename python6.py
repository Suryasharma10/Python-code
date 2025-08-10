# recursion
"""def sum_n(n):
    if(n == 0):
        return 0
    else:
        return sum_n(n-1) + n 
    
sum=sum_n(7)
print(sum)
"""
#input output file
def find_word():
   count=1
   word ="pursuing"
   data = True
   with open("surya.txt","r") as f:
       while data:
          data =f.readline()
          if(word in data):
             print(count)
             return
          count+=1
   return -1

find_word()
