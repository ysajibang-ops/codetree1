A=input()
B=input()

gkq=""
gkq1=""

for i in A:
    if '0'<=i<='9':
        gkq+=i

    else:
        pass

for i in B:
    if '0'<=i<='9':
        gkq1+=i

    else:
        pass

print(int(gkq)+int(gkq1))