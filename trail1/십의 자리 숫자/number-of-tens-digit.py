fltmxm=list(map(int, input().split()))

cnt=[0]*10

for i in fltmxm:
    if i==0:
        break
    gkq=i//10

    if gkq>=10:
        cnt[gkq]+=1


for j in range(1,10):
    print(f"{j} - {cnt[j]}")


