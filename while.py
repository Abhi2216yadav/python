def fac_no(n):
    if(n==0):
        return 0
    return fac_no(n-1)+n
print(fac_no(10))