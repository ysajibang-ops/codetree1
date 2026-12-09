text=input()
fltmxm=[]

for i in range(len(text)):
    order=i+1

    if order%2==0:
        fltmxm.append(text[i])

for j in fltmxm[::-1]:
    print(j,end="")

