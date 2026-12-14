N=int(input())


fltmxm=[int(input()) for _ in range(N)]

gkq=sum(fltmxm)
gkq=str(gkq)
a= gkq[1:]+gkq[0]

print(a)

# n = int(input())
# s = str(sum(int(input()) for _ in range(n)))
# print(s[1:] + s[0])
