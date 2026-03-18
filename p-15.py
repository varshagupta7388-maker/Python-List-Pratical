temps=[32,36,33,38,30,37,39]
hot_days=0
for t in temps:
    if t<35:
        hot_days+=1
print("numbers of hot days:",hot_days)