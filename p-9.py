#Write a program that takes a list of names and a "search_name" from the user. 
# Print the index where the name is found, or "Not Found."
names=["Aarti","Suchita","Anu","Tanu","Priya"]
search_name= input("enter name to search: ")
if search_name in names:
    print("Found at index")
else:
    print("Not found")
