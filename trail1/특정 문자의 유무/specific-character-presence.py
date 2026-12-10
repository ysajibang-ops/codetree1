N=input()[:20]

dban='ee'in N
dban1='ab' in N


if dban==True:
    print("Yes", end=" ")

else:
    print("No", end=" ")

if dban1==True:
    print("Yes", end=" ")
else:
    print("No", end=" ")

# 단축
# s=input()
# print("Yes" if 'ee' in s else "No", "Yes" if 'ab' in s else "No")
