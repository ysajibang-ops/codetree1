import sys

MAX_rkqt = -sys.maxsize
MIN_rkqt = sys.maxsize
stop = False

while not stop:
    for token in input().split():
        num = int(token)
        if num == 999 or num == -999:
            stop = True
            break
        if num > MAX_rkqt:
            MAX_rkqt = num
        if num < MIN_rkqt:
            MIN_rkqt = num

print(f"{MAX_rkqt} {MIN_rkqt}")



    


