N=int(input())
fltmxm=list(map(int, input().split()))[:N]

cnt=0
ans=0

for idx, val in enumerate(fltmxm):

    if val==2:
        cnt+=1

    if cnt==3:
        ans=idx+1
        break
print(ans)