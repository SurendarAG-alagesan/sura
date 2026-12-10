num=[1,2,3,4,5,6,7,8,9]
sch=list(map(lambda a: a*2 , num ))
print(sch)

good=[28,48,29,59,65,89]
res=list(filter(lambda b : b%2==0, good))
print(res)

hell=[78,98,67,56,45,4,]
fal=sorted ( hell ,key=lambda y : y )
print(fal)