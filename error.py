# print("end")
# class AgeInvalidError(Exception):
#    pass

# print("start")
# try:
#     age=int(input("enter the age : "))
#     print(age)
#     if age<=0:
#      raise AgeInvalidError("enter the valid age")
    
# except Exception as e:
#     print(e)

# finally:
#     print("execution is done")

# print("end")

# print("start")

# try:  

    
#     a=int(input("enter the number"))
#     b=int(input("enter the number"))
#     c=a/b
#     print(c)

#     print()
#     # num=[1,2,3,4]
#     # print(num[4])

# except ValueError as e:
#     print(e)



# print("end")

print ("start")
try:
    sum1=int(input("enter your favourite number: "))
    sum2=int(input("enter your favourite number: "))
    sum=sum1+sum2
    if sum<0:
        raise Exception("Enter valid number")

   
except Exception as q:
    print(q)
else:
    print(sum)
finally:
    print("My name is surendar")    

