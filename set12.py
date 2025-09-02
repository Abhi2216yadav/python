tup=(1,36,9,36,25,36,49,64,36,100)
x=int(input("ENter number to search :"))
indx=0
for val in tup:
    if(val==x):
        print("Number is found at index",indx)
        
    indx+=1
else:
        print("Finding....")
 