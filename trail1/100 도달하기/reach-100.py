N=int(input())

tnduf=[0,0]
tnduf[0],tnduf[1]=1,N

while tnduf[-1]<=100:
    tnduf.append(tnduf[-1]+tnduf[-2])

print(*tnduf)


