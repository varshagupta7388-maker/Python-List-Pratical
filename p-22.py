marks=[78,35,90,40,55]
pass_count=0
for m in marks:
    if m>=40:
        print(m, "-PASS")
        pass_count+=1
    else:
        print(m,"-FAIL")
print("Totl students passes: ",pass_count)