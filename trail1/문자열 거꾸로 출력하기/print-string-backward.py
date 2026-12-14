br=True

fltmxm=[]

while br:
    text=input()

    if text=="END":
        br=False
    else:
        fltmxm.append(text)

for i in fltmxm:
    print(i[::-1])