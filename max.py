n=int(input("\nEnter First number :"))
m=int(input("\nEnter second number :"))
l=int(input("\nEnter third number :"))
if(n>m and n>l):
    print("\nMax number is first =",n)
elif(m>n and m>l):
    print("\nMax number is second=",m)
else:
    print("\nMax number is third=",l)