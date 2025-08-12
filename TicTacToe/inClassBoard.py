import math

global possibleEndings
possibleEndings = set()

def setGlobals(K):
    global rowColDiags
    rowColDiags = [{idx for idx in range(rs, rs + K)} for rs in range(0, K*K, K)]
    rowColDiags += [{idx for idx in range(cs, K*K, K)} for cs in range(K)]
    rowColDiags += [{idx for idx in range(0, K*K, K+1)}] + [{idx for idx in range(K-1, K*K-1, K-1)}]

def findPossibleMoves(brd):
    return {idx for idx in range(len(brd)) if brd[idx] == "."}

def makeMove(brd, tkn, idx):
    return brd[:idx] + tkn + brd[idx+1:]

def generateAllBoards(brd, tkn):
    return {makeMove(brd, tkn, idx) for idx in findPossibleMoves(brd)}

def ticTacToeCt(brd, tkn):
    return sum(1 for rcd in rowColDiags if all(brd[idx] == tkn for idx in rcd))

def score(brd):
    return 1 if ticTacToeCt(brd, 'x') > 0 else (-1 if ticTacToeCt(brd, 'o') > 0 else 0)

def isGameOver(brd):
    return score(brd) != 0 or "." not in brd

def bruteForce(brd, tkn):
    if isGameOver(brd):
        possibleEndings.add(brd)
        return
    posMoves = findPossibleMoves(brd)
    for idx in posMoves:
        newBoard = makeMove(brd, tkn, idx)
        bruteForce(newBoard, 'x' if tkn == 'o' else 'o')
        
def getPossibleOptions(brd):
    xCount = brd.count('x')
    oCount = brd.count('o')
    totalNumPoss = math.factorial(xCount) * math.factorial(oCount)
    return totalNumPoss

setGlobals(3)
print(rowColDiags)
bruteForce(".........", 'x')
print(len(possibleEndings))
print(sum(getPossibleOptions(brd) for brd in possibleEndings))