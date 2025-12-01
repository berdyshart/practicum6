A, B = map(int, input().split("x"))
C, D, E = map(int, input().split("x"))
counter = 0
s1 = [A, B]
for i in [A, B]:
    for j in [C, D, E]:
        if j <= i:
            break
    else:
        print("нет")
        break
else:
    print("да")
