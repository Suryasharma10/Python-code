#reverse first and last digit of string
""""def new_str(str):
    print("old string is :",str)
    newstring=str[-1]+str[1:-1]+str[0]
    print("new string is :",newstring)
new_str(input("enter set of characters\t"))

#to count vowel in string
def count_vowel(str):
    count=0
    vowel=("aeiouAEIOU")
    for var in str:
        if var in vowel:
            count+=1
    print(count)
str="hello world"
count_vowel(str)

import random
lis=[1,2,3,4,5,6,7,8]
random.shuffle(lis)
print(lis)"""

import math
def heo(num):
    for i in range(1,num+1):
        print(i)
    return math.factorial(num)
num=int(input("enter number"))
print(heo(num))