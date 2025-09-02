def fac_value(a):
    i=1
    fac=1
    while i<=a:
        fac*=i
        i+=1

    return fac
a=int(input("Enter number:"))
value=fac_value(a)
print(f"The fac value of given number(a) is:{value:.2f}")
