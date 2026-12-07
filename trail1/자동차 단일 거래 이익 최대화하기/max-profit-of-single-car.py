
n = int(input())
price = list(map(int, input().split()))[:n]

mi=price[0]
ma_p=0

for now_p in price:
  propit=now_p-mi

  if propit>ma_p:
    ma_p=propit

  if now_p<mi:
    mi=now_p
  
print(ma_p)




  
    