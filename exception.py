print("ATM Money withdraw")
bal=int(input("Enter your account balance : "))
draw=int(input("Enter your withdrwal amount : "))
try:
    if draw<=bal:
        print(bal-draw)

except Exception as e:
    print(e)
finally:
    print(bal)        
