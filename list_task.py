print("To find the largest number")
number=[10,45,23,89,12,67]
large=0
for number in number:
    if number>large:
        large=number

print("Largest number : ",large)


print("Remove the duplicate element")
number=[10,20,10,30,20,40,50]
new=[]
count=0
for i in number :
    if i not in new :
        new. append(i) 

print(new)        

for j in number :
        if i!=j:
            count=count+1
        if count == len(new):

            new.append(i)
print ("Without dup:",new)    
        


print("Second largest number")
number=[10,50,30,80,60,70]
new=number[0]
sec=number[0]
for i in number:
    if i>new:
        sec=new
       
        new=i
    elif i>sec and i!=new:
        sec=i
print("Second number",sec)  


print("Even and odd")
number=[10,15,20,25,30,35,40]
even=[]
odd=[]
for i in number :
    if i%2 == 0:
        even=even + [i]
    else :
        odd = odd +[i]

print("Even",even) 
print("Odd",odd)           

print ("common elements")
list1=[10,20,30,40,50]
list2=[30,40,50,60,70]
equal=[]

for i in list1:
    for j in list2:
        if i==j:
            equal=equal+[i]
print("Common are: ",equal)

print("Move all the zeroes")
number = [0,10,0,20,30,0,40]
new=[]
for i in number:
    if i!=0:
        new.append(i)
for i in number :
    if i==0:
        new.append(i)
print(new)
     
 #   for i in count:
 #       number.append((i))

#print(number)        
print("Find the missing vallues")
number=[1,2,3,5,6,7,8,]
sum=0
sum1=0
for i in range (1,9):
    sum=sum+i

print("sum is: ",sum)
for j in number:
    sum1=sum1+j
    miss=sum-sum1
print("Missing numbers: ",miss)


