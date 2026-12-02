
rufrhk=list(map(int, input().split()))

count=[0]*7

for i in range(1,7):
    cnt=0

    for j in rufrhk:
        if i==j:
            cnt+=1
    
    print(f"{i} - {cnt}")
# 다른버전
# rufrhk=list(map(int, input().split()))
# count=[0]*7

# for i in rufrhk:
#     count[i]+=1

# for j in range(1,7):
#     cnt=count[j]
#     print(f"{j} - {cnt}")

