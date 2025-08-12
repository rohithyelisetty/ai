import sys; args = sys.argv[1:]

possibleOptions = {"1", "2", "3", "4", "5", "6", "7"}
if args:
    startpzl = args[0]
startpzl = "".join(["." * (24)])
constraintSets = [{0, 1, 2, 6, 7, 8}, {2, 3, 4, 8, 9, 10}, {5, 6, 7, 12, 13, 14}, 
                      {7, 8, 9, 14, 15, 16}, {9, 10, 11, 16, 17, 18}, {13, 14, 15, 19, 20, 21}, {15, 16, 17, 21, 22, 23},
                      {0, 1, 2, 3, 4}, {5, 6, 7, 8, 9, 10, 11}, {12, 13, 14, 15, 16, 17, 18}, {19, 20, 21, 22, 23},
                      {5, 12, 13, 19, 20}, {0, 6, 7, 14, 15, 21, 22}, {1, 2, 8, 9, 16, 17, 23}, {3, 4, 12, 11, 18},
                      {1, 0, 6, 5, 12}, {3, 2, 8, 7, 14, 13, 19}, {4, 10, 9, 16, 15, 21, 20}, {11, 18, 17, 22, 23}]

def isInvalid(pzl):
    for setV in constraintSets:
        setVals = []
        for idx in setV:
            setVals.append(pzl[idx])
        for option in possibleOptions:
            if setVals.count(option) > 1: return True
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
    if pzl == "": print("NO SOLUTION"); return
    print("  ", end="")
    for i in range(5):
        print(pzl[i] + " ", end="")
    print()
    for i in range(2):
        for j in range(7):
            print(pzl[5 + i * 7 + j] + " ", end="")
        print()
    print("  ", end="")
    for i in range(19, 24):
        print(pzl[i] + " ", end="")
    print()

printBand(bruteForce(startpzl))

# Rohith Yelisetty, pd 3, 2025