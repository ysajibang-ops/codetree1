text=input()[:20]
fltmxm=list(text)
br=True

while br:
    wjdtn=int(input())

    if wjdtn>=len(fltmxm):
        fltmxm.pop(-1)
    else:
        fltmxm.pop(wjdtn)

    gkq="".join(fltmxm)
    print(gkq)

    if len(fltmxm)==1:
        br=False


    

        