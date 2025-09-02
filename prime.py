low=int(input("Enter lower value:"))
upp=int(input("Enter Upper value:"))

for num in range(low,upp+1):
    order=len(str(num))
    temp=num
    sum=0

    while temp>0:
        sum+=(temp%10)**order
        temp//=10

    if(num==sum):
        print(num)

