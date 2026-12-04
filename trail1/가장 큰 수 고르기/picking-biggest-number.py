import sys

max_n=-sys.maxsize

zms=list(map(int, input().split()))

for i in zms:

    if i>max_n:
        max_n=i
    else:
        pass

print(max_n)

