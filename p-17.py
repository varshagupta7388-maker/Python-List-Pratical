temps=[35,32,37,39,33,30,34]
highest=temps[0]
for t in temps:
    if t>highest:
        highest=t
print("highest temp",highest)
