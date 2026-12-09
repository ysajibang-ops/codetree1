A = input()

answk=A[0]
cnt=1
res=""
for i in A[1:]:

    if i==answk:
            cnt+=1

    else:
        res+=f"{answk}{cnt}"
        cnt=1
        answk=i

res += f"{answk}{cnt}"
print(f"{len(res)}\n{res}")


        

        
        
        
    
