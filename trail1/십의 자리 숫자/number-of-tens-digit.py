fltmxm=list(map(int, input().split()))

cnt=[0]*10

for i in fltmxm:
    if i==0:
        break
    gkq=i//10

    if gkq>0:
        cnt[gkq]+=1


for j in range(1,10):
    print(f"{j} - {cnt[j]}")


# 압축버전
# arr = list(map(int,input().split()))
# count = [0 for _ in range(10)]

# for i in arr:
#     if i == 0: break
#     count[i // 10] += 1

# for i in range(1,10):
#     print(f"{i} - {count[i]}")
