# for i in range(1,6):
#   for j in range(i,5):
#     print(" ",end=' ') 

#   for k in range (1,i+1):
#      print("*",end=" ")  
     
#   print( )
# for i in range(1,6):
#   for j in range(i,5):
#     print(" ",end=' ') 

#   for k in range ((i*2)-1):# star=(i*2)-1,,,,,, i=line number
#      print("*",end=" ")  
     
#   print( )
#  diamond made of star
for i in range(1,6):
  for j in range(i,5):
    print(" ",end=' ') 

  for k in range ((i*2)-1):# star=(i*2)-1,,,,,, i=line number
     print("*",end=" ")  
     
  print( )
for i in range(4,0,-1):
  for j in range(5,i,-1):
    print(" ",end=' ') 

  for k in range ((i*2)-1):# star=(i*2)-1,,,,,, i=line number
     print("*",end=" ")    
  print()   
#output
#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         *   