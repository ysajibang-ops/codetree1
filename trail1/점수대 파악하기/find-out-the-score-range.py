fltmxm=list(map(int, input().split()))

wjatn=[0 for i in range(11)]

for i in fltmxm:

    if i==0:
        break
    
    tlq=i//10

    if tlq>0:
        wjatn[i]+=1

for j in (100,0,-10):
    print(f"{j} - {wjatn[j]}")
        
    

    