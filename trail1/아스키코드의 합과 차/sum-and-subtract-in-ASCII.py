text1,text2=input().split()

gkq=ord(text1)+ord(text2)

if ord(text1)-ord(text2)>0:
    ck=ord(text1)-ord(text2)
else:
    ck=ord(text2)-ord(text1)




print(gkq,ck)