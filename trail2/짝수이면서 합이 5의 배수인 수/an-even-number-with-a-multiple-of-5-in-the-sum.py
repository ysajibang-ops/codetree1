n = int(input())

def print_Wkrtn(n):
    gkq=(n%10)+(n//10)
    gkq1=(gkq%5==0)

    return n%2==0 and gkq1

if print_Wkrtn(n):
    print("Yes")
else:
    print("No")



