print("sum of all the odd numbers")
N=int(input("Enter the value of N: "))
total = 0
for i in range(1,N+1):
    if i%2!=0:
        total+=i
       
       
print(total)



print("using for fibonacci series ")
a=0
b=1
n=int(input("enter the value of N: "))
for i in range (n):
    print(a)
    c=a+b
    a=b
    b=c
    
       
print("To reverse the given number")
n=int(input("Enter a number: "))
rev=0
for i in range(len(str(n))):
    digit = n % 10 
    rev = rev*10+digit
    n=n//10

print("Reversed nuber :",rev)

print("To check wheather the no is prime or not")
n=int(input("Enter the no: "))
count=0
if n>1:
    for i in range (1,n+1):
        if n%i==0:
            count+=1

    if count == 2:
        print("Prime number")
    else:
        print("Not a prime number")
else:
    print ("Not a prime number")         

print("Find the largest number: ")
n=int(input("Enter a number: "))
large=0
for i in str(n):
    if int(i)>large:
        large=int(i)

print("Largerst digit:",large)        




n=int(input("Enter a nnumber: "))
for i in range (1,11):
    print(n,"x",i,"=",n*i)

n = int(input("Enter the N:"))
for i in range (1,n+1):
    if i%3==0 and i%5==0:
        print ("fizzbuzz") 
    elif i%3==0:
        print("fizz")
    elif i%5==0:
        print("buzz")
    else:
        print(i)    




            



