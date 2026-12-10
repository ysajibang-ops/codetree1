A,B=input(),input()

rlfdl=len(A)
cnt=0

for i in range(rlfdl-1):

    if A[i]==B[0] and A[i+1]==B[1]:
        cnt+=1

print(cnt)

# a=input()
# b=input()
# cnt=0
# for i in range(len(a)):
#     if a[i:i+2]==b:
#         cnt+=1
# print(cnt)
