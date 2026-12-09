N=int(input())
text=[]
for i in range(N+1):
    text.append(input())

cnt=0
rlfdl=0
for j in text:

    if j[0]==N:
        rlfdl+=len(j)
        cnt+=1

aver=rlfdl/cnt

print(f"{cnt} {aver:.2f}")
    

