N=int(input())

dnjsth=list(map(int,input().split()))

for i in range(1,10):
     cnt=0

     for j in dnjsth:
          if j==i:
               cnt+=1

     print(cnt)

