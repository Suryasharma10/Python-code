#factorial function
def fact(n):
    fact=1
    for i in range(1, n+1):
        fact*=i
    print(fact)
fact(6)
#USD CONVERTER
USD=int(input())
def converter(USD):
    INR = USD * 84.5
    print(USD,"USD =",INR,"INR")
converter(USD)

#ODD EVEN
n=int(input())
def check(n):
    if(n%2==0):
        print(f"{n} is even")
    elif(n%2!=0):
        print(f"{n} is odd")
    else:
        print("invalid number")
check(n)