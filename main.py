import hashlib
import random
import string

c = string.ascii_lowercase

l = random.randint(1, 64)
r = "".join(random.choice(c) for _ in range(l))
import hashlib


d = r

e = hashlib.md5(d.encode("utf-8")).hexdigest()

print(e)


print('hash guess game start')
print('max 64 character \n lowercase English letters')
print(f'hash :{r}')
while True:
    try:
        
        s = str(input(" "))
    except ValueError:
        print("")
        continue

    if r != s:
        print("wrong")

    else:
     print("excellent!")
     break
