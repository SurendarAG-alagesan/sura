for i in range (5):
    
    for j in range (4):
        print(" "*i+"*"*4,end="  ")

    print(" ")  

    for i in range (5):
        print(" "*i +"*"*4)
    print(" ")     


print("Reverse number triangle pattern")
for i in range(1,5):
    for j in range (i,5):
        print(j,end=" ")    

    print("   ") 

print("Diamond pattern")
n=5
for i in range (1,n+1):
    print(" "*(n-i) + "*  "*(i-1)+"*")
    for i in range (n-1,0,-1):
        print(" "*(n-i)+"*  "*(i-1)+"*") 
    print(" ")      


print("Palandromic sequence")
for i in range (1,5):
    for j in range (i,0,-1):
        print(j,end=" ")
    for j in range(2,i+1):    
        print(j, end=" ")
    print(" ")    


for i in range (1,7):
    
    for k in range (1,7):
        print("*", end=" " )
    
    print("") 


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



"""print(" ")
n=4
for i in range (1,2*n):
    for j in range (1,2*n):
    

for i in range(1,6):
    for j in range (1,6):
        print("*",i,end=" ")
    print(" ")  """   

for i in range (5):
    for j in range (5):
        if i==0 or i==4 or j==0 or j== 4:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print(" ")        


#for i in range () 

print ('Rhombus pattern ')
n=5
for i in range (n):
    print(" "*i + "*"*4)

print("K pattern ")
n=5
for i in range(n,0,-1):
    print("* "*i)

for i in range (2,n+1):
    print("* "*i)  


print(" Right pascals triangle " )
n=5
for i in range (1,n+1):
    print("* "*i)

for i in range (n-1,0,-1):
    print("* "*i)  
    
    
print(" Hollow Triangle ")
n=6
for i in range (1,n+1):
    for j in range (1,2*i):
        if j==1 or j==2*i-1 or i==n:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print(" ")    

print("Mirror image ")
n=4
for i in range (1,n+1):
    print("  "*(n-i),end=" ")
    for j in range (i,n+1):
        print(j,end=" ")
    print(" ")

for i in range(n-1,0,-1):
    print("  "*(n-i),end=" ")
    for j in range (i,n+1):
        print(j,end=" ")
    print(" ")    


print("Hollow reverse triangle ")
n = 5

for i in range(n, 0, -1):
    for j in range(1, 2*i):
        if i == n or j == 1 or j == 2*i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()



            

