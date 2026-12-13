N=input()


print(N)
for i in range(len(N)):
    N=N[-1]+N[:-1]
    print(N)
