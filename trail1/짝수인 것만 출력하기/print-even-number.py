N=int(input())
dnjsth=list(map(int, input().split()))

Wkrtn=[]

for i in dnjsth:
    if i%2==0:
        Wkrtn.append(i)
    else:
        pass

for j in Wkrtn:
    print(j, end=" ")