import sys

n = int(input())
nums = list(map(int, input().split()))[:n]

ma = -sys.maxsize
found = False  # 중복되지 않는 정수가 하나라도 있는지 기록

for i in nums:
    if nums.count(i) == 1:
        if i > ma:
            ma = i
            found = True

if found:
    print(ma)
else:
    print(-1)


# found 안 쓴 버전
# n = int(input())
# nums = list(map(int, input().split()))[:n]

# ma = -1  # 조건에 맞는 수가 없을 때의 기본값을 아예 -1로 설정

# for i in nums:
#     if nums.count(i) == 1 and i > ma:
#         ma = i

# print(ma)

