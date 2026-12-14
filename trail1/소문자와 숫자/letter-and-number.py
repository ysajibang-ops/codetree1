a=input()[:100]
result=""

for i in a:

    if 'A'<=i<='Z':
        result+=chr(ord(i)-ord('A')+ord('a'))

    elif ('a'<=i<='z') or ('0'<=i<='9'):
        result+=i

print(result)

        
