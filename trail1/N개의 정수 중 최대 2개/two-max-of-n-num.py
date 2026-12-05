n = int(input())
a = list(map(int, input().split()))[:n]

desc_a=sorted(a, reverse=True)

print(desc_a[0],desc_a[1])

