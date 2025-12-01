N, K, M = map(int, input().split())
print( (N//K + int(N%K != 0))*M*2 )