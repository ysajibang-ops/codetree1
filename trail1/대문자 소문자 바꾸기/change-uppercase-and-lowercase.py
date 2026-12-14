A=input()
rufrhk=""
for i in A:

    if 'A'<=i<='Z':
        rufrhk+=chr(ord(i)-ord('A')+ord('a'))

    elif 'a'<=i<='z':
        rufrhk+=chr(ord(i)-ord('a')+ord('A'))

print(rufrhk)
        