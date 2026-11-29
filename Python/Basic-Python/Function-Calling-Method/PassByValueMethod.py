def disp(a,b):
    a=a+10
    b=b+10
    print("Value of a inside function :",a)
    print("Value of b inside function :",b)
print("Enter the value of a & b")
a=int(input())
b=int(input())
print("Value of a before function :",a)
print("Value of b before function :",b)
disp(a,b)
print("Value of a after function :",a)
print("Value of b after function :",b)