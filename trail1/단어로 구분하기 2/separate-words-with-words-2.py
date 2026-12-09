text=list(input().split())[:201]

for idx, val in enumerate(text):
    order=idx+1

    if order%2==1:
        print(val)
    else:
        pass
