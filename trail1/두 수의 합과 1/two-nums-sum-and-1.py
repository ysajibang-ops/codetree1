A,B=map(int,input().split())

gkq=str(A+B)
cnt=0

for i in gkq:

    if i=='1':
        cnt+=1

print(cnt)