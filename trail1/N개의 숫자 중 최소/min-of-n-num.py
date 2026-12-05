# import sys
# n = int(input())
# a = list(map(int, input().split()))

# rkqt=sys.maxsize
# rotn=0

# for i in a:
#     if i<rkqt:
#         rkqt=i


# for j in a:

#     if rkqt==j:
#         rotn+=1

# print(f"{rkqt} {rotn}")

n = int(input())
a = list(map(int, input().split()))

rkqt=a[0]
rotn=0

for i in a[1:]:
    if i<rkqt:
        rkqt=i

for j in a:
    if j==rkqt:
        rotn+=1

print(f"{rkqt} {rotn}")

