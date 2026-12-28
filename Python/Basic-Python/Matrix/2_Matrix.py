r=3
c=3
arr=[[0 for i in range(r)]for j in range(c)]
print("Enter ant element")
for i in range(0,r):
    for j in range(0,c):
        print("arr[",i,"][",j,"]=",end="")
        arr[i][j]=int(input())
print("Matrix Element")
for i in range(0,r):
    for j in range(0,c):
        print(arr[i][j],end=" ")
    print()