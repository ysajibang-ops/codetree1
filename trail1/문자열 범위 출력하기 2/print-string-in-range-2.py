text=input()[:100]
wjdtn=int(input())

for i in text[::-1][:wjdtn]:
    print(i, end="")

# cnt활용법
# text=input()[:100]
# wjdtn=int(input())
# cnt=0

# for i in text[::-1]:
#     print(i, end="")
#     cnt+=1
    
#     if cnt==wjdtn:
#         break
    
