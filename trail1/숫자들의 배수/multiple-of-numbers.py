N=int(input())

qotn=[]
rotn=0

for i in range(1,11):
    multi=N*i
    qotn.append(multi)

    if multi%5==0:
        rotn+=1
        if rotn==2:
            break

print(*qotn)

    
