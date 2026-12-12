A = input()
B = input()
fltmxm_A=list(A)
fltmxm_B=list(B)


br=True

while br:
    found=False

    for i in range(len(fltmxm_A)-len(fltmxm_B)+1):
        
        if fltmxm_A[i:i+len(B)]==fltmxm_B:
            del fltmxm_A[i:i+len(fltmxm_B)]
            found=True
            break

    if not found:
        br=False

gkq="".join(fltmxm_A)
print(gkq)





