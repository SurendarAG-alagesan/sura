print("ATM withdrawal")
balance=int(input("Enter your account balance:  "))
withdrawal=int(input("Enter your withdrawal amount: "))
if balance>=withdrawal :
    print("sufficient balance:")
    if withdrawal%100==0:
        print("It is multiple of 100")
    else:
        print("Not a multiple of 100")
else:
    print("incuficient balance")

print("  ")
print(" Shopping discount ")
bill=int(input("Enter the purchase amount: "))
member=input("Are you a membership holder (YES OR NO): ")
if bill>=5000:
    if member=="YES":
        print("The member will get 20% discount")
        dicount=bill*20/100
    else :
        print("The member will get 10% discount")
        discount=bill*10/100
else:
    print("No discount")

print(" ")
print(" Triangle type :")
a=int(input("Enter the first angle of the triangle: "))
b=int(input("Enter the second angle of the triangel:  "))
c=int(input("Enter the third angle of the triangle: "))
if a+b+c==180:
    if a==b and b==c:
        print("It is equilateral triangle:")
    if a==b or b==c or c==a:
        print("It is isoceles triangle:")
else:
    print("It is scalen triangel")

print(" ")
print("College admission:")
a=int(input("Enter your maths mark: "))
b=int(input("Enter your physics mark: "))
c=int(input("Enter your chemistry mark: "))
if a>=80:
    if b>=70:
        print("enough mark for physics ")
    else:
        print("low mark in physics")
    if c>=60:
        print("enough mark for the chemistry")
    else:
        print("low mark in chemistry")
    if a>=80 and b>=70 and c>=60:
        print("eligible for college admission")
    else :
        print("not met eligible criteria")
else:
    print("Not eligibbel for college admission")
 