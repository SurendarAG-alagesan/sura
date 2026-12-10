"""for i in range (8):
    for j in range (i+1):
        print("*",end=" ")
    print(" ")     

print(" ")
print(" ")
for i in range (5):
    for j in range (4):
        print("*",end=" ")
    print(" ")    

for i in range ():
    for j in range ()"""






print("  ")

n = 4

for i in range(1, 2*n):
    for j in range(1, 2*n):
        if (i == 1 or i == 2*n-1) and j % 2 != 0:
            print("*", end=" ")
        elif i == j or i + j == 2*n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

print( " ")


for i in range(8):
    num = 1
    for j in range(8-i-1):
        print(" ", end=" ")

    for j in range(i+1):
        print(num, end="   ")
        num = num * (i-j) // (j+1)

    print()