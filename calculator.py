print("Calculator")
print("Addtion (+)")
print("Subtraction (-)")
print("Multiplication (*)")
print("Division(/)")
a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c=input("Oerators(+,/,*,-)")
if c == "+":
    print("sum =",a+b )
    
elif c == "-":
        print("diffrence = ",a-b)
elif c == "*":
        print("multiplication =",a*b)
elif c == "/":
        print("division = ",a/b)
else :
    print(" invalid input")


print("in nested form calclator")
print("Calculator")
print("Addtion (+)")
print("Subtraction (-)")
print("Multiplication (*)")
print("Division(/)")
a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c=input("Oerators(+,/,*,-)")
if c == "+":
    print("sum = ",a+b)
else:
    if c == "-":
        print(" subtration = ",a-b)
    if c == "*":
        print(" multiplicaction = ",a*b)    
    if c == "/":
        print(" division = ", a/b)
    else :
        print("invalid input")