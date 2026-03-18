import random
numbers=[]
for i in range(10):
    numbers.append(random.randint(1,100))
    for num in numbers:
        print(num*2)