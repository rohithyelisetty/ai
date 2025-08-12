import sys; args = sys.argv[1:]

def makePairs(strArgs):
    dimArr = [int(arg) for arg in strArgs.split()]
    h, w = dimArr[:2]
    boxes = [(dimArr[i], dimArr[i + 1]) for i in range(2, len(dimArr), 2)]
    return h, w, boxes

def possible(boxes, h, w):
    return h * w >= sum([h * w for h, w in boxes])

def makePossibles(boxes, h, w):
    psbls = []
    for box in boxes:
        dim1, dim2 = box
        boxPsbls = []
        for i in range(h * w):
            iW, iH = i % w, i // w
            if dim1 + iW <= w and dim2 + iH <= h:
                cSet = {i + j * w + k for j in range(dim2) for k in range(dim1)}
                boxPsbls.append(cSet)
            if dim1 != dim2 and dim2 + iW <= w and dim1 + iH <= h:
                cSet = {i + j * w + k for j in range(dim1) for k in range(dim2)}
                boxPsbls.append(cSet)
        psbls.append((box, boxPsbls, False))
    return psbls
        
def updatePsbls(psbls, boxes, boxIdx, cSet):
    psblsCopy = [(box, [*boxPsbls], placed) for box, boxPsbls, placed in psbls]
    psblsCopy[boxIdx] = (boxes[boxIdx], [], True)
    for idx, (box, boxPsbls, placed) in enumerate(psblsCopy):
        removing = []
        for psbl in boxPsbls:
            if len(psbl - cSet) < len(psbl):
                removing.append(psbl)
        for psbl in removing:
            boxPsbls.remove(psbl)
        psblsCopy[idx] = (box, boxPsbls, placed)
    return psblsCopy

def findBestBox(psbls):
    minLen = 10000
    minPsbls = []
    minBox = ()
    for box, boxPsbls, placed in psbls:
        if not placed:
            if len(boxPsbls) == 1:
                return [(box, boxSet) for boxSet in boxPsbls]
            if len(boxPsbls) < minLen:
                minLen = len(boxPsbls)
                minPsbls = boxPsbls
                minBox = box
    return [(minBox, boxSet) for boxSet in minPsbls]

def updateDict(gDict, w, box, cSet, h):
    gDictCopy = {key : gDict[key] for key in gDict}
    orientation = getOrient(h, w, box, cSet)
    for i in cSet:
        gDictCopy[i] = (cSet, orientation)
    return gDictCopy

def getOrient(h, w, box, cSet):
    startIdx = min([*cSet])
    maxIdx = startIdx + (box[0] - 1) * w + (box[1] - 1)
    if box[0] > h or box[1] > w:
        return (box[1], box[0])
    if maxIdx in cSet:
        return box
    return (box[1], box[0])

def isInvalid(psbls):
    for box, boxPsbls, placed in psbls:
        if not placed and len(boxPsbls) == 0:
            return True
    return False

def complete(psbls):
    for box, boxPsbls, placed in psbls:
        if not placed: return False
    return True
        
def decomposed(gDict):
    used = []
    finalStr = ""
    for key in gDict:
        cSet, box = gDict[key]
        if not cSet:
            finalStr += "1x1" + " "
        elif cSet not in used:
            finalStr += str(box[0]) + "x" + str(box[1]) + " "
            used.append(cSet)
    return finalStr

def bruteForce(psbls, gDict, boxes, w, h):
    if isInvalid(psbls): return ""
    if complete(psbls): return decomposed(gDict)
    listOfChoices = findBestBox(psbls)
    for box, cSet in listOfChoices:
        psblsCopy = updatePsbls(psbls, boxes, boxes.index(box), cSet)
        gDictCopy = updateDict(gDict, w, box, cSet, h)
        bF = bruteForce(psblsCopy, gDictCopy, boxes, w, h)
        if bF: return bF
    return ""

strArgs = " ".join(args)
strArgs = strArgs.replace("x", "X").replace("X", " ")
h, w, boxes = makePairs(strArgs)
if not possible(boxes, h, w): 
    print("No solution")
    exit()

psbls = makePossibles(boxes, h, w)
gDict = {i : (set(), ()) for i in range(h * w)}
bF = bruteForce(psbls, gDict, boxes, w, h)
if bF:
    print(f"Decomposition: {bF}")
else:
    print("No solution")

# Rohith Yelisetty, pd 3, 2025