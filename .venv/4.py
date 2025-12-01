s = input()
sym = "abcdefgh"
n1 = sym.index(s[0])+1
n2 = int(s[1])
if n1%2 + n2%2 in [0, 2]:
    print("чёрный")
else:
    print("белый")


