dnjsth=list(map(int, input().split()))


for idx, val in enumerate(dnjsth):
    
    if val%3==0:
        print(dnjsth[idx-1])
        break


