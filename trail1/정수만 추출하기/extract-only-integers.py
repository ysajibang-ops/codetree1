A,B=input().split()
gkq=""
gkq1=""
for i in A:
    if '0'<=i<='9':
        gkq+=i

    else:
        break

for i in B:
    if '0'<=i<='9':
        gkq1+=i

    else:
        break

print(int(gkq)+int(gkq1))