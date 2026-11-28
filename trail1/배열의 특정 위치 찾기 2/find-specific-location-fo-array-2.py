# wjdtn=list(map(int, input().split()))

# ghftn=[]
# Wkrtn=[]

# for idx, val in enumerate(wjdtn):

#     order=idx+1

#     if order%2!=0:
#         ghftn.append(val)
#     else:
#         Wkrtn.append(val)

# if sum(ghftn)>=sum(Wkrtn):
#     print(f"{sum(ghftn)-sum(Wkrtn)}")
# else:
#     print(f"{sum(Wkrtn)-sum(ghftn)}")




# 고수용
wjdtn=list(map(int, input().split()))

ghftn=[]
Wkrtn=[]

for order, val in enumerate(nums, start=1):
    if order % 2 != 0:
        ghftn += val
    else:
        Wkrtn += val
print(abs(ghftn - Wkrtn))