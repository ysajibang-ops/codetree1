A,B=map(int,input().split())

fltmxm=[]
wprhq=[]

while A>1:

     sksnrl=A%B
     fltmxm.append(sksnrl)
     A//=B

qls=[0]*B
for j in fltmxm:
     qls[j]+=1


for i in qls:
     if i>0:
          wprhq.append(i**2)

print(sum(wprhq))
     
     

