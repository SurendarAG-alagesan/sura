path="C:\\Users\\DELL - SYS 1\\Desktop\\GenzPY\\demo.txt"
file=open(path,"x")
print("file created")
file.close()

file_write=open(path,"w")
file_write.write("vignesh the topper of the python class")
print("file written successfull")
file_write.close()

file_append=open(path,"a")
file_append.write("\nsurendar the topper of the python class")
print("file append successfull")
file_append.close()

read_file=open(path,"r")
print(read_file.read())
read_file.close()


import os

if os.path.exists(path=path):
    print("path is exists")
    os.remove("demo.txt")
    print("deleted")
else:
    print("path don't exists")


with open(path,"x") as file:
   print("file create")