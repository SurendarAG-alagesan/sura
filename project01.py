import  os
path="D:\\Genzpy"
while os.path.exists(path):

    print("TO CREATE A FILE CLICK:1")
    print("TO WRITE THE FILE CLICK:2")
    print("TO READ THE FILE CLICK:3")
    print("TO APPEND THE FILE CLICK:4")
    print("TO DELETE THE FILE CLICK:5")
    print("TO TERMINATE OR EXIST THE  FILE CLICK:6")

    choice=int(input("Enter Your Choice : "))

    if os.path.exists(path=path):
        match choice:
            case 1:
                    if os.path.exists(path==path):
                        name=(str(input("ENTER THE FILE NAME : ")))
                        path=f"D:\\Genzpy\\{name}.txt"
                        lock=open(path,"x")
                        lock.close()

                        print("SUCESSFULLY CREATED THE FILE") 
                    else:
                         print("FILE HAS NOT CREATED")

             
            case 2:
                    if  os.path.exist(path==path):
                        s=input("enter the file name")
                    elif os.path.exists(s):


                            data=input("Enter  the content: ")
                            lock_write=open(path,"w")
                            lock_write.write(data) 
                            lock_write.close()
                            print("Updated")

                    else:
                        print("YOUR FILE IS NOT SAME")             


            case 3:
                    if os.path.exists(path==path):
                        name=input("Enter your file name : ")
                    elif os.path.exists(name):
                            lock_read=open(path,"r")
                    
                            print("\nfile content: ")
                            print(lock_read())
                            lock_read.close()
                            print("Updated")

                    else:
                        print("INVALID PATH")

            case 4:
                    if os.path.exist(path==path):
                        name=input("Enter the file name: ")
                    elif os.path.exists(name):
                            data=input('Enter the content: ')
                            f=open(name,"a")
                            f.write("\n"+ data)
                            f.close()                   
                            print("Updated")
                    else:
                        print("Invalid Path")

            case 5:
               
                    name=input("Enter the file name: ")

                    if os.path.exists(name):
                            os.remove(name)
                            print("Deleted")

                    else:
                        print("No file excist")

            case 6: 
                    print("Exite")
                    break                    

            case default :
                    print("Invalid choise")