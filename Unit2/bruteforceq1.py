import sys; args = sys.argv[1:]

n = int(args[0])
possibleOptions = {str(i) for i in range(n)}
startpzl = "".join(["." * (n * n)])

def isInvalid(pzl):
    for i in range(n):
        row = []
        col = []
        for j in range(n):
            row.append(pzl[i + j * n])
            col.append(pzl[i * n + j])
        for option in possibleOptions:
            if row.count(option) > 1 or col.count(option) > 1: return True
    
    leftdiag = []
    rightdiag = []
    for i in range(n):
        leftdiag.append(pzl[i * (n + 1)])
        rightdiag.append(pzl[(i + 1) * (n - 1)])
    for option in possibleOptions:
        if leftdiag.count(option) > 1 or rightdiag.count(option) > 1: return True
    return False
        

def bruteForce(pzl):
    if isInvalid(pzl): return ""
    if "." not in pzl: return pzl
    empty = pzl.index(".")
    for option in possibleOptions:
        subPzl = pzl[:empty] + option + pzl[empty + 1:]
        bF = bruteForce(subPzl)
        if bF: return bF
    return ""

def printBand(pzl):
    if pzl == "": print(""); return
    for i in range(n):
        for j in range(n):
            print(pzl[i * n + j], end="")
        print()

printBand(bruteForce(startpzl))

# Rohith Yelisetty, pd 3, 2025