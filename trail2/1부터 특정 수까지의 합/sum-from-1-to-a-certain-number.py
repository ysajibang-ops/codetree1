n = int(input())


def add(n):
    gkq=0
    for i in range(1,n+1):
        gkq+=i
    return gkq//10

total=add(n)

print(total)