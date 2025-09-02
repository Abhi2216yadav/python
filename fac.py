def monotonic(arr):
    incresing=decreasing=True
    for i in range(1,len(arr)):
        if(arr[i]>arr[i-1]):
            decreasing=False
        elif(arr[i]<arr[i-1]):
            incresing=False
    return incresing or decreasing
arr1=[1,2,3,4,-34,2,22,1,5453]
arr2=[-1,-2,-3]
arr3=[-0,0,0,0]
print("Monotonic =",monotonic(arr1))
print("Monotonic =",monotonic(arr2))
print("Monotonic =",monotonic(arr3))

