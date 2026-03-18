#Ask a user for a fruit name. Check if it exists in your fruit_basket list using the in keyword.
fruit_basket=["apple","banana","orange","mango","grapes"]
fruit= input("Enter a fruit name: ")
if fruit in fruit_basket:
    print("fruit is available in the basket")
else:
    print("fruit is not available in basket")

fruit_basket=["Apple","Banana","Mango"]
fruit=input("Enter a fruit name")
if fruit in fruit_basket:
    print("")