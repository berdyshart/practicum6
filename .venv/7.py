K = int(input())
if K % 7 == 0 or K % 5 == 0:
    print("да")
else:
    while K >= 7:
        K -= 7
        if K % 5 == 0:
            print("да")
            break
    else:
        if K == 0 or K == 5:
            print("да")
        else:
            print("нет")
