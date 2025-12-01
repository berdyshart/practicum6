a, b = map(int, input().split("x"))
K = int(input())
A, B = min(a, b)-1, max(a, b)-1
for i in range(1, A+1):
    if i*(B+1) == K or (A+1-i)*(B+1) == K:
        print("да")
        break
else:
    for i in range(1, B + 1):
        if i * (A + 1) == K or (B + 1 - i) * (A + 1) == K:
            print("да")
            break
    else:
        print("нет")