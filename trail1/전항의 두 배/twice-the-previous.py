tnduf=list(map(int,input().split()))


for i in range(8):
     tnduf.append(tnduf[-1]+2*tnduf[-2])

print(*tnduf)

