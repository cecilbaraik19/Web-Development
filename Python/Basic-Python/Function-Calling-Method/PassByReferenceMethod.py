# Pass the parameter inside the function, value will be permanently change
from array import*
def disp(arr):
    l=len(arr)
    for i in range(0,1):
        arr[i]=arr[i]+2
    print("Array Element Inside Function")
    for i in range(0,1):
        print(arr[i],end="")
arr=array('i',[])
print("Enter array size")
s=int(input())
print("Enter array element")
for i in range(0,s):
    n=int(input())
    arr.append(n)
print("Array Element Before Function")
for i in range(0,s):
    print(arr[i],end="")
print()