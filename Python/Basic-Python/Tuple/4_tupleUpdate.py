x = ("apple","mango","Banana")
print("Tuple Items :",x)
y=list(x)
y[1]="cherry"
x=tuple(y)
print("After Update :",x)