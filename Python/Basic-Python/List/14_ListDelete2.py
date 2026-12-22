thisList=["Apple","Mango","Banana","Cherry"]
print("List Items")
print(thisList)
del thisList
print("List items after Delete:")
print(thisList)

#this will throw an error because This [del thisList] statement in line 4 deletes the entire variable thisList, not just its elements.Python tries to access a variable that no longer exists.