fltmxm=list(map(int, input().split()))

wjatn=[0]*11

for i in fltmxm:

    if i==0:
        break
    
    tlq=i//10

    if tlq>0:
        wjatn[tlq]+=1

for j in range(10,0,-1):
    print(f"{j*10} - {wjatn[j]}")
        
    

    