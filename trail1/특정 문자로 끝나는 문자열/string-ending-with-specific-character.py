text=[]
for i in range(11):
    text.append(input())
    
cnt=0
for j in text[:-1]:
    
    if j[-1]==text[-1]:
        print(j)
        cnt+=1

if cnt==0:
    print("None")



