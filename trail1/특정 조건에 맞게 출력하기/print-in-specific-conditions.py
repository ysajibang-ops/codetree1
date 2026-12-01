wjdtn=list(map(int, input().split()))

fltmxm=[]

for i in wjdtn:

    if i==0:
        break
    if i%2==0:
        i=i//2
        fltmxm.append(i)

    else:
        i=i+3
        fltmxm.append(i)

print(*fltmxm)

# 다른아이디어
# n_list = list(map(int,input().split()))

# for i in n_list:
#     if i==0:
#         break
#     elif i%2==0:
#         print(i//2, end=" ")
#     elif i%2!=0:
#         print(i+3, end=" ")
