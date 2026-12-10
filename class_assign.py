
res= lambda a:a**3

print(res(6))

go=lambda a: "Positive" if a>0   else "negative" if a<0 else "zero"
print(go(5))

small=lambda a,b: a if a<b else b
print(small(56,12))

rec=lambda l,b:l*b
print(rec(12,5))

age=lambda a: "eligible" if a>=18 else "not eligible"
print(age(45))

num=[1,2,3,6,5,4,9,8,7]
mul=list(map(lambda a:a*2,num) )
print(mul)

rs=[1,2,3,6,5,4,7,8,9]
even=list(filter(lambda a:a%2==0,rs))
print(even)
