N=input()

fltmxm=list(N)

for idx,val in enumerate(fltmxm):

    if val=="e":
        fltmxm.pop(idx)
        break

gkq="".join(fltmxm)
print(gkq)