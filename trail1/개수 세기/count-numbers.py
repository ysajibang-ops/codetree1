N,M=map(int, input().split())

fltmxm=list(map(int, input().split()))[:N]

cnt=0

for idx, val in enumerate(fltmxm):

    if val==M:
        cnt+=1

print(cnt)