"""num=10
value=0
a=1
while a<=num:
    if a%2!=0:
        value+=a
    num+=1
print(value)"""


print(" Sum of odd numbers")
n=10
total=0
i=1
while i<=n:
    if i%2!=0:
        total+=i
    i+=1
print(total)

print("Reversing the no:")
n=int(input("Enter the rev no: "))
rev=0
digit=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev)

print("Find the largest number:")
n=int(input("Enter a number: "))
large=0
digit=0
while n>0:
     digit = n%10
     if digit>large:
        large=digit
     n=n//10
print(large)

print("prime no:")
i=1
n=int(input("Enter the no: "))
a=0
while n>=i:
    if n%i==0:
        a+=1


    i+=1   


if a==2:
        print("It is prinme no :") 
else :
        print("It is not a prime:") 

print("Fibonacii series")
n=int(input("Enter the no:") )
a=0
b=1
i=1
while i<=n:
    print(a)
    c=a+b
    a=b
    b=c
    
    i+=1

print("Multioplication table ")
n=int(input("enter the value: "))
i=1
while i<=10:
    print(n,"x",i,"=",n*i)
    i+=1

print("FizzBuzz functions; ")
i=1
n=int(input("Enter the number : "))
while i<=n:
    if i%3==0 and i%5==0:
        print("FizzBuzz")
    elif i%3==0:
        print("Fizz")
    elif i%5==0:
        print("Buzz")
        
    i+=1       """



"""print("print the no from 1-10")
n=1
i=10
while i<=n:
    print(i)
    i+=1
print("Print the no from 10-1")
 n=10
 i=1
 while i<=n:
    print(i)
    i-=1

