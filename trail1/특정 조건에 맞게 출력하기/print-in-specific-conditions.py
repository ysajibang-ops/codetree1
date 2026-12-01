wjdtn=list(map(int, input().split()))

fltmxm=[]

for i in wjdtn:

    if i==0:
        break
    if i%2==0:
        i=i//2
        fltmxm.append(i)

    else:
        i=i+3
        fltmxm.append(i)

print(*fltmxm)
