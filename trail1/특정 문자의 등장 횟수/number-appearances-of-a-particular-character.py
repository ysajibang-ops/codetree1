# N=input()[:20]
# N.lower()

# cnt=0
# sub=0

# for i in 

# if 'ee' in N:
#     cnt+=1

# if 'eb' in N:
#     sub+=1

# print(f"{cnt} {sub}")



N=input()[:20]
N.lower()

rlfdl=len(N)

cnt=0
cnu=0
for i in range(rlfdl-1):

    if N[i]=='e' and N[i+1]=='e':
        cnt+=1

    if N[i]=='e' and N[i+1]=='b':
        cnu+=1

print(cnt,cnu)
        
