N = input().strip().lower()  #보완+ .strip().lower()>> 대소문자를 구분하지 않아야 한다면
cnt=0

fltmxm=["apple", "banana", "grape", "blueberry", "orange"]

for i in range(5):
    order=i+1

    if   len(fltmxm[i]) > 3 and fltmxm[i][3]==N or fltmxm[i][2]==N:  #보완+ len(fltmxm[i]) > 3 and 문자의길이가 3을 넘어야 성립
        print(fltmxm[i])
        cnt+=1

print(cnt)

    