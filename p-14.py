prices=[56,244,200,35,600]
total=0
for price in prices:
    total+=price
average=total/len(prices)
print("total bill",total)
print("average",average)