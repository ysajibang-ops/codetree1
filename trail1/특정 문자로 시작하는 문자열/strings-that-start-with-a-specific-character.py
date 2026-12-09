N=int(input())
text=[]
for i in range(N+1):
    text.append(input())

cnt=0
rlfdl=0
for j in text[:-1]:

    if j[0]==text[-1]:
        rlfdl+=len(j)
        cnt+=1

if cnt>0:
    aver=rlfdl/cnt
else:
    aver=0

print(f"{cnt} {aver:.2f}")
    

