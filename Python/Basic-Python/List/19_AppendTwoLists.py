list1=['a','b','c']
list2=[1,2,3]
print("List 1:",list1)
print("List 2:",list2)

for x in list2:
    list1.append(x)
print("After Appending two lists:")

print(list1)
