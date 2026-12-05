# import sys

# MAX_rkqt = -sys.maxsize
# MIN_rkqt = sys.maxsize
# stop = False

# while not stop:
#     for token in input().split():
#         num = int(token)
#         if num == 999 or num == -999:
#             stop = True
#             break
#         if num > MAX_rkqt:
#             MAX_rkqt = num
#         if num < MIN_rkqt:
#             MIN_rkqt = num

# print(f"{MAX_rkqt} {MIN_rkqt}")



fltmxm=list(map(int, input().split()))

Ma=fltmxm[0]
Mi=fltmxm[0]

for i in fltmxm:

    if i==999 or i==-999:
        break
    
    if i>Ma:
        Ma=i
    if i<Mi:
        Mi=i

print(f"{Ma} {Mi}")



