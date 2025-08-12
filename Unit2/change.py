import sys
sys.setrecursionlimit(100000)


CACHEC = {}
def change(n, coinLst):
    if n == 0: return 1
    if n < 0: return 0
    if len(coinLst) == 0: return 0
    key = (n, *coinLst)
    if key in CACHEC: return CACHEC[key]
    sum = change(n-coinLst[0], coinLst) + change(n, coinLst[1:])
    CACHEC[key] = sum
    return sum

print(change(10000, [100, 50, 25, 10, 5, 1]))