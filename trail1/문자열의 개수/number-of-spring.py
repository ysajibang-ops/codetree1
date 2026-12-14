fltmxm=[]
br=True

while br:

    text=input()

    if text=='0':
        br=False
    else:
        fltmxm.append(text)

print(len(fltmxm))

for i in range(len(fltmxm)):
    order=i+1

    if order%2!=0:
        print(fltmxm[i])


