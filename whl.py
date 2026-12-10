for i in range (1,5):
    for j in range (i):
        print(" ", end=" ")
    for j in range (i,5):
        print(j, end=" ")
    print()    

print(" ")
print(" ")
for i in range (4,0,-1):
    for j in range (i+1):
        print(j,end=" ")
    print(" ")        

print(" ")
print(" ")
num=1
for i in range (8):
    for j in range (i):
        print(num, end=" ")
        num+=1

    print(" ")  

print(" ")
print(" ")
for i in range (8):
    for j in range (i+1):
        if (i+j)%2==0:
            print(1,end=" ")
        else :
            print(0,end=" ")
    print(" ")                  



print(" ")
n=4
"""for i in range (1,2*n):
    for j in range (1,2*n):
    

for i in range(6):
    for j in range (6):
        print("*",i,end=" ")
    print(" ")       

for i in range (5):
    for j in range (5):
        if i==0 or i==4 or j==0 or j== 4:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print(" ")        


for i in range ()"""