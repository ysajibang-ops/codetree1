
N=int(input())
fltmxm=list(map(int, input().split()))[:N]

fltmxm.sort()
mi=fltmxm[1]-fltmxm[0]

for idx in range(0,N-1):

    if mi>fltmxm[idx+1]-fltmxm[idx]:
        mi=fltmxm[idx+1]-fltmxm[idx]

print(mi)

    

