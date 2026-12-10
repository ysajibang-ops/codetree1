N=input()[:20]
N.lower()

rlfdl=len(N)

cnt=0
cnu=0
for i in range(rlfdl-1):

    if N[i]=='e' and N[i+1]=='e':
        cnt+=1

    if N[i]=='e' and N[i+1]=='b':
        cnu+=1

print(cnt,cnu)
        


# N = input()

# ee, eb = 0, 0
# for i in range(len(N) - 1):
#     if N[i:i+2] == 'ee':
#         ee += 1
#     elif N[i:i+2] =='eb':
#         eb += 1
# print(ee, eb)

# n = input()

# cnt_ee = 0
# cnt_eb = 0

# for i in range(1,len(n)):
#     if "ee" == n[i-1:i+1]:
#         cnt_ee += 1
#     elif "eb" == n[i-1:i+1]:
#         cnt_eb += 1
# print(cnt_ee, cnt_eb)
        
