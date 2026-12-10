"""for i in range (1,7):
    
    for k in range (1,7):
        print("*", end=" " )
    
    print("") """  


print(" ")
print(" ")

     
for i in range (1,6):

    for j in range (1,6):
        if i==1 or i==5 or j==1 or j==5:
            print("*",end=" ")

        else :
            print(" ",end=" ")

    print("") 

print(" ")
print(" ")
for i in range (1,6):
    
    for j in range(i):
        print(j+1,end="")
    print("")



print(" ")
print(" ")
for i in range (5,0,-1):
    
    for j in range(i):
        print(j+1,end="")
    print("")


print(" ")
print(" ")
for i in range (1,6):

    for a in range(i):
        print("*",end="")
    print("")



print(" ")
print(" ")
for i in range (6,0,-1):

    for a in range(i):
        print("*",end="")
    print("")


print(" ")
print(" ")
for i in range (0,5,1):

    for a in range(i):
        print("*",end="")
    print("")
