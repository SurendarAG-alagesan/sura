# print("udsing def keyword double the value")
# def double(a):
#     return a*2
# numbers=[1,2,3,4,5]
# print(list(map(double,numbers)))


# print("using lambda function double")
# number=[1,2,3,4,5]
# final=list(map(lambda n:n*2,number))
# print(final)

# print("using def")
# number=[1,2,3,4,5]
# def square(n):
#     return n**2

# print(list(map(square,number)))

# print("lamda")
# number=[1,2,3,4,5]
# final=list(map(lambda n:n**2,number))
# print(final)

# print(" using def")
# rst=["6","7","8","9"]
# def to(n):
#     return int(n)
# print(list(map(to,rst)))

# print("using lambda")
# number=["1","2","3","4","5"]
# last=list(map(lambda n:int(n),number))
# print(last)

# print("using def")
# name=["raavi","guru","philip","kumar"]
# def give(n):
#     return n.upper()
# print(list(map(give,name)))




# print("using def")
# number=[1,2,3,4,5,6]
# def hell(n):
#     return n%2==0
# print(list(filter(hell,number)))

# print("using lambda")
# number=[1,2,3,4,5,6]
# you=list(filter(lambda n:n%2==0,number))
# print(you)

# print("using def")
# odd=[1,2,3,4,5,6]
# def jk(n):
#     return n%2!=0
# print(list(filter(jk,odd)))

# print("using lambda")
# number=[1,2,3,4,5,6]
# lo=(list(filter(lambda n:n%2!=0,number)))
# print(lo)

# print("using def")
# poss=[-5,-2,0,3,8]
# def no(n):
#     return n>0
# print(list(filter(no,poss)))

# print("using lambda")
# jass=[-5,-2,0,3,8]
# ao=list(filter(lambda n:n>0,jass))
# print(ao)

print("using def")
ani=["cat","elephant","dog","tiger"]
def fill(ani):
    length=[]
    for i in ani:
        if len(i)>4:
            length.append(i)
    return length
print(fill(ani))

print("using lambda")
lc = (list(filter(lambda i:len(i)>4,ani)))
print(lc)

# print("using def")
# rest=["programing"]
# def jk(rest):
#     length=[]
#     for i in rest:
#         if i in "a,e,i,o,u":
#             length.append(i)
#     return length
# print(jk(rest))

# print("using lambda")
# bl = list(filter(lambda i: i in "a,e,i,o,u",rest))
# print(bl) 

# print("using def")
# no = [1,2,3,4,5]
# def find(no):
#     result=0
#     for i in no:
#             result = result + 1
#     return result
# print(find(no))

# print("using lambda")
# lp = (list(filter(lambda i:i+1,no)))
# print(lp)


words = ["apple", "banana", "kiwi"]
lengths = []
for i in words:
    lengths.append(len(i))



print(lengths)