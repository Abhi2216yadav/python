# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)
#     print("End")
# show(3)    
def fac(n):
    if(n==0 or n==1):
        return 1
    return fac(n-1)*n
print(fac(10))