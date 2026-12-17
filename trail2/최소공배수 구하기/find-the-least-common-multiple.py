# n, m = map(int, input().split())

# def print_min(n,m):
#     L=0
#     mi=0
    
#     for i in range(min(n,m),0,-1):
#         if n%i==0 and m%i==0:
#             L=i
#             break

#     mi=(n*m)//L
#     print(mi)

# print_min(n,m)



n, m = map(int, input().split())

def print_min(n,m):
    L=0
    mi=0
    
    for i in range(min(n,m),0,-1):
        if n%i==0 and m%i==0:
            L=i
            break

    
    mi=(n//L)*m
    print(mi)

print_min(n,m)
