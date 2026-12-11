N=input()
fltmxm=list(N)

f_1=fltmxm[0]
s_2=fltmxm[1]

for idx, val in enumerate(fltmxm):

    if val==s_2:
        fltmxm[idx]=f_1

gkq="".join(fltmxm)

print(gkq)