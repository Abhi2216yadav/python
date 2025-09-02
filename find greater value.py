a=int(input("enter first number :")) 
b=int(input("enter second number :")) 
c=int(input("enter third number :")) 
d=int(input("enter fourth number :")) 
if(a>=b and a>=c and a>=d):
    print("larger no",a)
elif(b>=a and b>=c and b>=d):
    print("larger no",b)
elif(c>=a and c>=b and c>=d):
    print("larger no",c)
else:
    print("larger no",d)    