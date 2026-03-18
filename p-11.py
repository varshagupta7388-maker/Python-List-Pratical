numbers=[-5,3,-2,8]
new_list=[]
for num in numbers:
    if num<0:
        new_list.append(-num)
    else:
        new_list.append(num)
print(new_list)