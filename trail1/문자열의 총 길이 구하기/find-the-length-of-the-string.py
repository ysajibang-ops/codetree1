text=list(map(str, input().split()))[:201]
rlfdl=0
for i in text:
    rlfdl+=len(i)

print(rlfdl)


