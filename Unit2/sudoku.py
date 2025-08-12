import sys; args = sys.argv[1:]
import time
import math

def updateStats(keyPhrase):
    if keyPhrase in STATS:
        STATS[keyPhrase] += 1
    else:
        STATS[keyPhrase] = 1

def printSinglePuzzle(pzl):
    print("\n".join(pzl[rs: rs + N] for rs in range(0, N * N, N)))

def get_height_width(length):
    sqrt_length = int(math.sqrt(length))
    for i in range(sqrt_length, 0, -1):
        if length % i == 0:
            height = i
            width = length // i
            return height, width

def setGlobals(pzl):
    global N, h, w, constraintSets, NBRS, SYMSET, POSPSBLS, PSBLSINIT
    N = int(math.sqrt(len(pzl)))
    h, w = get_height_width(N)
    constraintSets = getConstraintSet(N, h, w)
    
    NBRS = {idx : set() for idx in range(len(pzl))}
    for cSet in constraintSets:
        for idx in cSet:
            NBRS[idx] = NBRS[idx].union(cSet)
    for idx in NBRS:
        NBRS[idx] -= {idx}
    
    finalPzl = pzl.replace(".", "")
    SYMSET = {symbol for symbol in finalPzl}
    allSymsPossible = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    for i in range(0, N):
        if len(SYMSET) == N: return
        if allSymsPossible[i] not in SYMSET:
            SYMSET.add(allSymsPossible[i])
        

def getConstraintSet(n, h, w):
    constraintSets = []
    for i in range(n):
        row = set()
        col = set()
        for j in range(n):
            row.add(i + j * n)
            col.add(i * n + j)
        constraintSets.append(row)
        constraintSets.append(col)
    
    subblockSets = []
    rowStarts = [h * h * w * i for i in range(w)]
    startingBlocks = [rs + (i * w) for rs in rowStarts for i in range(h)]
    for start in startingBlocks:
        cSet = set()
        for i in range(h):
            for j in range(w):
                cSet.add(start + i * n + j)
        subblockSets.append(cSet)
    constraintSets = constraintSets + subblockSets
    return constraintSets

def makePSBLS(pzl):
    psbls = []
    for nbr in NBRS:
        if pzl[nbr] != ".":
            psbls.append((1000, nbr, set()))
        else:
            nbr_vals = {pzl[idx] for idx in NBRS[nbr] if pzl[idx] != "."}
            options = SYMSET - nbr_vals - {pzl[nbr]}
            psbls.append((len(options), nbr, options))
    return psbls

def findBestSpot(psbls):
    minLen = 1000
    minIdx = -1
    minOptions = set()
    for optimalLength, idx, options in psbls:
        if optimalLength == 1:
            return [(idx, option) for option in options]
        elif optimalLength < minLen:
            minLen = optimalLength
            minIdx = idx
            minOptions = options
    return findBestSym([(minIdx, minOption) for minOption in minOptions], psbls)

def findBestSym(lstOfChoices, psbls):
    for sym in SYMSET:
        allPos = {idx for idx in range(N * N) if sym in psbls[idx][2]}
        for cs in constraintSets:
            vals = cs.intersection(allPos)
            if len(vals) > 0 and len(vals) < len(lstOfChoices):
               lstOfChoices = [(val, sym) for val in vals]
    return lstOfChoices
       
def updateNbrs(idx, val, psbls):
    psblsCopy = [*psbls]
    psblsCopy[idx] = (1000, idx, set())
    for nbr in NBRS[idx]:
        if psblsCopy[nbr][0] != 1000:
            nbrOptions = psblsCopy[nbr][2] - {val}
            psblsCopy[nbr] = (len(nbrOptions), nbr, nbrOptions)
    return psblsCopy

def isInvalid(lastIDXChanged, psbls):
    if lastIDXChanged != -1:
        for nbrIdx in NBRS[lastIDXChanged]:
            if psbls[nbrIdx][0] == 0:
                return True
    return False

def bruteForce(pzl, lastPosChanged, psbls):
    if isInvalid(lastPosChanged, psbls): 
        return ""
    if "." not in pzl: return pzl
    lstOfChoices = findBestSpot(psbls)
    updateStats(f"CHOICES{len(lstOfChoices)}")
    for bestIdx, option in lstOfChoices:
        newNbrsDict = updateNbrs(bestIdx, option, psbls)
        subPzl =[*pzl]
        subPzl[bestIdx] = option
        bF = bruteForce("".join(subPzl), bestIdx, newNbrsDict)
        if bF: return bF
    return ""

def checkSum(pzl, possibleOptions):
    ascii_dict = {}
    min_ascii = 10000
    for i in possibleOptions:
        ascii_dict[i] = ord(i)
        if ord(i) < min_ascii: min_ascii = ord(i)
    return sum([ascii_dict[char] - min_ascii for char in pzl])

if ".txt" in args[0]:
    with open(args[0]) as f:
            pzlList = [line.strip() for line in f]
    global STATS
    STATS = {}
    for idx, pzl in enumerate(pzlList):
        starttime = time.time()
        setGlobals(pzl)
        endPzl = bruteForce(pzl, -1, makePSBLS(pzl))
        check = checkSum(endPzl, SYMSET)
        print(f"{idx + 1 : 4}: {pzl}\n      {endPzl} {check} {time.time() - starttime:.3g}s")
    print(STATS)
else:
    pzl = args[0]
    setGlobals(pzl)
    printSinglePuzzle(bruteForce(pzl, -1, makePSBLS(pzl)))

# Rohith Yelisetty, pd 3, 2025