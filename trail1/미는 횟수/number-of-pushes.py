A=input()
B=input()

L=len(A)
br=True
cnt=0

while br:
    A=A[-1]+A[:-1]
    cnt+=1

    if A==B:
        br=False

    elif cnt==L:
        cnt=-1
        br=False
    
    
print(cnt)
