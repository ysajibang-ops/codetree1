# word=["L", "E", "B", "R", "O", "S"]

# N=input()

# idx=-1

# for i in range(len(word)):

#     if word[i]==N:
#         idx=i
    

# if idx==-1:
#     print("None")

# else:
#     print(idx)


word=["L", "E", "B", "R", "O", "S"]

N=input()

idx=-1

for i, val in enumerate(word):

    if val==N:
        idx=i

if idx==-1:
    print("None")
else:
    print(idx)


        