A, B = map(int, input().split("x"))
if A >= 6.5*2:
    print("нет")
elif B <= ( (2*6.5)**2 - A**2 )**0.5:
        print("да")
else:
    print("нет")
