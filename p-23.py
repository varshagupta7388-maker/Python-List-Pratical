runs=[45,60,10,80,55,90]
total=0
highest=runs[0]
count_50=0
for r in runs:
    total+=r
    if r>highest:
        highest=r
    if r>50:
        count_50+=1
print("Total runs:", total)
print("Highest score:", highest)
print("Matches with more than 50 runs: ",count_50)