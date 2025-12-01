s = input()
sym = "abcdefgh"
n1, n2 = map(str, s.split("-"))
if abs(sym.index(n1[0])-sym.index(n2[0])) + abs( int(n1[1]) - int(n2[1]) ) == 3:
    print("верно")
else:
    print("неверно")