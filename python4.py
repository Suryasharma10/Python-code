'''name=input("name:")
print(name)
num=23
kam=234
mul=num*kam
print(mul)'''

#calculate simple interest
'''p=float(input("principle :"))
r=float(input("rate :"))
t=float(input("time :"))
si=(p*r*t)/100  #simple interest
print("simple interst is :",si)
'''
#odd even
'''num=int(input("num :"))
rem= num % 2
if(rem==0):
    print("even")
else:
    print("odd")'''

#greatest of three number 
'''num1=int(input("num1 :"))
num2=int(input("num2 :"))
num3=int(input("num3 :"))
if(num1>num2 & num1>num3):
    print(num1,"is greatest")
elif(num2>num3):
    print(num2,"is greatest")
else:
    print(num3,"is greatest")'''

#check number is multiple of 7 or not
num=int(input())
rem=num % 7
if(rem==0):
    print("num is a multiple of 7")
else:
    print("not amultiple of 7") 