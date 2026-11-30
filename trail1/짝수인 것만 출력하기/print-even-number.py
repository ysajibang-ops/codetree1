# 내가 한 방식
# N=int(input())
# dnjsth=list(map(int, input().split()))

# Wkrtn=[]

# for i in dnjsth:
#     if i%2==0:
#         Wkrtn.append(i)
#     else:
#         pass

# for j in Wkrtn:
#     print(j, end=" ")


#리스트 comprehension을 이용 한 방식 1
N=int(input())
dnjsth=list(map(int, input().split()))

Wkrtn=[i for i in dnjsth if i % 2==0]

print(*Wkrtn)

# 리스트 comprehension을 이용 한 방식 2
# a = int(input())
# b = list(map(int, input().split()))
# c = [i for i in b if i%2==0]
# for j in range(len(c)):
#     print(c[j],end=' ')
