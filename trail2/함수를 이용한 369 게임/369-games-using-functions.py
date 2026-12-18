a, b = map(int, input().split())
        


def print_369(a,b):
    cnt=0
    for i in range(a,b+1):
        s=str(i)
        if i%3==0 or '3' in s or '6' in s or '9' in s:
            cnt+=1
    return cnt
        
    
print(print_369(a,b))