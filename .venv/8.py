n = int(input())
lastnum = 0
for i in range(201):
    if 0 <= i < 10:
        n -= 1
    elif 10 <= i < 100:
        n -= 2
    elif 100 <= i:
        n -= 3
    lastnum = i
    if n == 0:
        print(lastnum%10)
        break
    elif n == -1:
        print(lastnum % 100 // 10)
        break
    elif n == -2:
        print(lastnum // 100)
        break

