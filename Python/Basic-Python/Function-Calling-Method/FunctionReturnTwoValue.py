def sum_sub(a,b):
    x=a+b
    y=a-b
    return x,y
print("Enter the value of a & b")
a=int(input())
b=int(input())
print("Value of a   :",a)
print("Value of b   :",b)
c,d = sum_sub(a,b)
print("Sum of two number    :",c)
print("Sub of two number    :",d)