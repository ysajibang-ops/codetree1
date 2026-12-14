n,A=input().split()
n=int(n)

cnt=0

for i in range(n):
    text=input()

    if text==A:
        cnt+=1

print(cnt)

