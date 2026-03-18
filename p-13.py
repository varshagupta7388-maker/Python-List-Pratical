ages=[12,34,23,17,36]
minors=[]
adults=[]
for age in ages:
    if age<18:
        minors.append(age)
    else:
        adults.append(age)
print("minors",minors)
print("adults",adults)