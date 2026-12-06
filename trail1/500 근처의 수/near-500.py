import sys
fltmxm=list(map(int, input().split()))[:10]

ma=-sys.maxsize
mi=sys.maxsize

for i in fltmxm:
    if i<500:
        if i>ma:
            ma=i
    if i>500:
        if i<mi:
            mi=i

print(ma,mi)


        
