scored=[45,60,10,80,55,90]
total=0
for num in scored:
    total+=num
highest=scored[0]
for num in scored:
    if num>highest:
        highest=num
print("total run:",total)
print("highest score",highest)