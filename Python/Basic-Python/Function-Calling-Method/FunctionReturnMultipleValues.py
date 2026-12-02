def all_operator(a,b):
    c=a+b
    d=a-b
    e=a*b
    f=a/b
    g=a%b
    return c,d,e,f,g
print("Enter the value of a & b")
a=int(input())
b=int(input())
print("Value of a:",a)
print("Value of b:",b)
r=all_operator(a,b)
for i in r:
    print("Result   :",i)