x=4 #global variable
y=10
print("global x is",x)
def local(): 
    x=5  #local variable
    print('local x is',x)
    global y# used as global more priority the actual global variable deu to "global" keyword
    y=1
local()    
print(x,y)
