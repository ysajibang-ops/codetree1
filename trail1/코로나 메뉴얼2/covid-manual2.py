a,b,c,d=0,0,0,0

for _ in range(3):
     rkarl, cpdhs_raw = input().strip().split()
     cpdhs = int(cpdhs_raw)
     if rkarl=="Y":

          if cpdhs>=37:
               a+=1
          else:
               c+=1
     elif rkarl=="N":
          if cpdhs>=37:
               b+=1
          else:
               d+=1

print(a, b, c, d, end=" ")
if a >= 2:
    print("E")
else:
    print()  




# 카운팅배열 적용 시
# # A, B, C, D 순서대로 인원수를 저장할 카운팅 배열
# count = [0] * 4

# for _ in range(3):
#     rkarl, cpdhs_raw = input().strip().split()
#     cpdhs = int(cpdhs_raw)
    
#     if rkarl == "Y":
#         if cpdhs >= 37:
#             count[0] += 1  # A
#         else:
#             count[2] += 1  # C
#     else:  # rkarl == "N"
#         if cpdhs >= 37:
#             count[1] += 1  # B
#         else:
#             count[3] += 1  # D

# # 배열 요소 출력 (언패킹 연산자 * 활용)
# print(*count, end=" ")

# # A 진료소 인원(count[0])이 2명 이상이면 E 출력
# if count[0] >= 2:
#     print("E")
# else:
#     print()




