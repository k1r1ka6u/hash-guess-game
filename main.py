import hashlib
import random
import string

a = string.ascii_lowercase

l = random.randint(1, 64)
r = ''.join(random.choice(a) for _ in range(l))
import hashlib


s = r

d = hashlib.md5(s.encode('utf-8')).hexdigest()

print('hash guess game start')
print('max 64 character \n lowercase English letters')
print(f'hash : {d}')
while True:
    try:
        
        s = str(input(' '))
    except ValueError:
        print('')
        continue

    if r != s:
        print('wrong')

    else:
     print('excellent!')
　　　print(f'Hashed data : {r}')
     break
