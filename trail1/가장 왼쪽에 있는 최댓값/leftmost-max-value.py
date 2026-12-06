# 내가 만든 아이디어
# n = int(input())
# a = list(map(int, input().split()))

# ma=a[0]
# ma_idx=0
# cnt=0
# fltmxm=[]

# for idx, val in enumerate(a[1:]):
#     if idx>ma:
#         ma_idx=idx
#         cnt+=1
    
#     if cnt>=2:
#         cnt가 1일때 ma_idx로 바꿈

# fltmxm.append(ma_idx)


# for idx, val in enumerate(a[:ma_idx]):
#     if idx>ma:
#         ma_idx=idx
#         cnt+=1
    
#     if cnt>=2:
#         cnt가 1일때 ma_idx로 바꿈

#     if a[0]==ma_idx:
#         fltmxm.append(1)


    
# print(*fltmxm)

# 1번 문제점
# cnt가 1일 때 ma_idx로 바꿈 아이디어: 문제에서 원하는 건 "최댓값이 여러 개일 때 가장 왼쪽 위치"입니다.
# 최댓값을 갱신할 때 부등호를 > (초과)로만 쓰면 나중에 같은 최댓값이 나와도 
# 안 바뀌므로 자연스럽게 가장 왼쪽 위치가 남습니다.
# cnt로 횟수를 세서 억지로 바꾸려 하면 오히려 기준이 흐려집니다.

# 2번 문제점
# for문을 2번만 쓰면 최댓값 위치가 왼쪽으로 줄어들면서 반복 횟수가 몇 번이 될지를 고정할 수 없습니다.
# 그래서 횟수가 정해지지 않은 반복에는 while문이 훨씬 자연스럽고 안전합니다


# 문제점을 보완한 방법
n = int(input())
a = list(map(int, input().split()))

fltmxm = []
end = n  # a[0]부터 a[end - 1]까지만 탐색 (처음엔 전체 n개)

while end > 0:
  ma = a[0]
  ma_idx = 0

  for i in range(1, end):
    if a[i] > ma:  # '>'를 써야 동점일 때 가장 왼쪽(먼저 나온 위치) 유지
      ma = a[i]
      ma_idx = i

  fltmxm.append(ma_idx + 1)  # 1부터 시작하는 위치로 기록

  if ma_idx == 0:  # 첫 번째 원소(위치 1)가 뽑히면 종료
    break

  end = ma_idx  # 뽑힌 최댓값 위치의 왼쪽(0 ~ ma_idx - 1)만 다음 탐색 대상으로 축소

print(*fltmxm)

# 개 쉬운 방법
# n = int(input())
# a = list(map(int, input().split()))

# # Please write your code here.
# while len(a)>0:
#     m = max(a)
#     i = a.index(m)
#     print(i+1,end=" ")
#     a=a[:i]
