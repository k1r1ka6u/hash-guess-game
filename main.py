import random
import string

c = string.ascii_lowercase

length = random.randint(1, 64)
r = "".join(random.choice(c) for _ in range(length))

print('hash guess game start')
print('max 64 character \n lowercase English letters')
print(f'hash :｛r｝')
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
