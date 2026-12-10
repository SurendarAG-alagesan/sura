print("Even or Odd")
a = int(input("Enter the no :"))
if a%2==0:
    print(" The given number is even")
else:
    print(" The given number is odd ")
print(" " )

print("Positive ,negetive or zero: ")
b = int(input("Enter the no"))
if b>0:
    print("The given number is Positive")
elif b<0:
    print("The given number is negative")
else:
    print("The given number is zero")

print(" ")
print(" Voting eligibility")
a=int(input("Enter the age: "))
if a>=18:
    print("He is eligible to vote")
else :
    print(" He is not eligible to vote")
print(" ")
print(" To find the largest of the two numbers: ")
x=int(input("Enter the value x: "))
y=int(input("Enter the value of y:"))
if x>y:
    print(" x is greater than y")
elif x<y:
    print(" y is greater than x")
else :
    print(" x and y are equal")

print("Pass or Fail")
mark=int(input("Enter the mark: "))
if mark >= 35:
    print(" The student is pass")
else :
    print("The student is failed")

print(" ")
print("Grade calculator")
a=int(input("Students mark: "))
if a>=90:
    print("The student got A grade")
elif 80<=a>=89:
    print("The student got B grade")
elif 70<=a>=79:
    print("The student got c grade")
elif 35<=a>=69:
    print("The student got d grade")
else:
    print("The student is failed")

print(" ")
print("To find leap year")
y=int(input())
if y%4==0:
    print("Its leap year")
else:
    print("Not a leap year")

print(" ")
print("divisibility check")
a=int(input())
if a%5 and a%3==0:
    print(" The number is divisible by 5 and 3")
else:
    print("It is not divisible by 5 and 3")
print(" ")
print("Electricity bill:")
a=int(input("give the unit reading: "))
if a<=100:
    print("rupees 2 per unit") 
elif 100<a>=200:
    print(" rupees 3 per unit")
else :
    print(" rupees 5 per unit")

print(" ")
print("Season :")
month=int(input(" Enter the month no: "))
if month== 12 or month== 1  or month== 2 :
    print("The season is winter")
elif month== 3 or month==4  or month==5:
    print("The season is Summer")
elif month== 6 or month==7 or month==8:
    print("The season is rainy")
elif month== 9 or month==10 or month==11 :
    print("The season is Autumn")
else:
    print("Invalid input:")

print(" ")
print(" Integer to float")
a=int(input(" Enter the number"))
b=float(a)
print(" value =",b)
print(" type ",type (b))

print(" ")
print(" Float to integer")
a=float(input(" Enter the decimal values: "))
print("Answer of float:",a)

print(" ")
print(" String to integer:")
a=int(input("Enter the string value 1:  "))
b=int(input("Enter the string value 2: "))
print("Sum of the value is :",a+b)

print(" ")
print("Integer to string")
a=input("Enter the integer value: ")
b=str(a)
print(b)

print(" ")
print("String to list")
a=input("Enter the string value")
b=list(a)
print(b)