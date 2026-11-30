num1, num2= map(int, input().split())

fltmxm=[0]*10

fltmxm[0],fltmxm[1]=num1, num2

for i in range(2,10):
    fltmxm[i]=(fltmxm[i-1]+fltmxm[i-2])%10

for j in fltmxm:
    print(j, end=" ")