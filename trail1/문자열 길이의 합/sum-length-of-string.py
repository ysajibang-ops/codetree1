N=int(input())

rlfdl=0
cnt=0

for i in range(N):
    fltmxm=list(map(str, input().split()))[:101]

    for j in fltmxm:
        rlfdl+=len(j)

        if j[0]=="a":
            cnt+=1

print(f"{rlfdl} {cnt}")





