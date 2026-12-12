#r=fead,w=over write,a=append=only write no over write

#f=open("file_handling/myfile.txt","w")  #write
f=open("file_handling/myfile.txt","a")  #append
f.write(" hello aman gupta\n")
f.close()
f=open("file_handling/myfile.txt","r")#read
text=f.read()
print(text)
f.close()
# import os
# print("current folder:",os.getcwd())
# print("files:",os.listdir())