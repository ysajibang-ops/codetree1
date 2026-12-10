N=int(input())

num=list(map(str, input().split()))[:N]
gkq=""

for i in num:
    
    for j in i:
        gkq+=j

        if len(gkq)==5:
            print(gkq)
            gkq=""
print(gkq)

# 문자 슬라이싱 방법
# N = int(input())
# s = "".join(input().split()[:N])

# for idx in range(0, len(s), 5):
#     print(s[idx:idx + 5])


# 정석방법
# N = int(input())
# nums = input().split()[:N]  # N개 기준으로 가져옴 (필요시 [:1000] 등 문제 제한 반영)

# cnt = 0
# for x in nums:
#     for j in x:
#         print(j,end="")
#         cnt+=1

#         if cnt==5:
#             print()

#             cnt=0


    

    