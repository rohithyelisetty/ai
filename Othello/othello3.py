import sys; args = sys.argv[1:]

def printBoard2D(board, possibleMoves, mostRecentMove):
    boardList = list(board)
    for move in possibleMoves:
        boardList[move] = "*"
    if mostRecentMove >= 0:
        boardList[mostRecentMove] = boardList[mostRecentMove].upper()
    boardFinal = "".join(boardList)
    return "\n".join(boardFinal[rs : rs + 8] for rs in range(0, 64, 8))
    
def findPossibleMoves(board, playToken, oppositeToken):
    boardList = list(board)
    possibleMoves = set()
    for idx, val in enumerate(boardList):
        if val == playToken:
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, -8, -1, 0))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, 8, 1, 0))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, -1, 0, -1))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, 1, 0, 1))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, -9, -1, -1))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, -7, -1, 1))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, 7, 1, -1))
            possibleMoves.add(findMoveHelper(board, oppositeToken, idx, 9, 1, 1))
    return possibleMoves - {-1}

def findMoveHelper(board, oppositeToken, idx, increment, hInc, wInc):
    move = False
    currIdx = idx + increment
    currH, currW = idx // 8 + hInc, idx % 8 + wInc
    while 0 <= currIdx < 64 and 0 <= currW < 8 and 0 <= currH < 8:
        val = board[currIdx]
        if val == oppositeToken:
            move = True
            currIdx += increment
            currH += hInc
            currW += wInc
        elif move and val == ".":
            return currIdx
        else: return -1
    return -1

def makeMove(board, tokenToMove, oppositeToken, moveIdx):
    boardList = list(board)
    boardList[moveIdx] = tokenToMove
    piecesToChange = []
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, -8, -1, 0)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, 8, 1, 0)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, -1, 0, -1)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, 1, 0, 1)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, -9, -1, -1)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, -7, -1, 1)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, 7, 1, -1)
    piecesToChange += makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, 9, 1, 1)
    for move in piecesToChange:
        boardList[move] = tokenToMove
    return "".join(boardList)

def makeMoveHelper(boardList, moveIdx, tokenToMove, oppositeToken, increment, hInc, wInc):
    currIdx = moveIdx + increment
    tempPieces = []
    currH, currW = moveIdx // 8 + hInc, moveIdx % 8 + wInc
    while 0 <= currIdx < 64 and 0 <= currW < 8 and 0 <= currH < 8 and boardList[currIdx] == oppositeToken:
        tempPieces.append(currIdx)
        currIdx += increment
        currH += hInc
        currW += wInc
    if 0 <= currIdx < 64 and 0 <= currW < 8 and 0 <= currH < 8 and boardList[currIdx] == tokenToMove:
        return tempPieces
    return []

board = "." * 27 + "ox......xo" + "." * 27
tokenToMove = "x"
xCount = 2
oCount = 2
moveIdx = -1

if args and len(args[0]) == 64:
    board = args[0].lower()
    xCount = board.count("x")
    oCount = board.count("o")
    tokenToMove = "x" if (xCount + oCount) % 2 == 0 else "o"
    args.pop(0)
if args and len(args[0]) == 1 and (args[0].lower() == "x" or args[0].lower() == "o"):
    tokenToMove = args[0].lower()
    args.pop(0)
moves = []
if args:
    moves = args

oppositeToken = "o" if tokenToMove == "x" else "x"
possibleMoves = findPossibleMoves(board, tokenToMove, oppositeToken)
if len(possibleMoves) == 0:
    holder = tokenToMove
    tokenToMove = oppositeToken
    oppositeToken = holder
    possibleMoves = findPossibleMoves(board, tokenToMove, oppositeToken)
    if len(possibleMoves) != 0:
        possibleMovesStr = "Possible moves for " + tokenToMove + ": " + str(possibleMoves)[1:-1]
    else:
        possibleMovesStr = 0
else:
    possibleMovesStr = "Possible moves for " + tokenToMove + ": " + str(possibleMoves)[1:-1]
print(printBoard2D(board, possibleMoves, -1)) 
print()
print(f"{board} {xCount}/{oCount}")
print(possibleMovesStr)

for move in moves:
    if move.isnumeric() or move[0] == "-":
            moveIdx = int(move)
    else:
        moveIdx = (ord(move[0].lower()) - ord("a")) + (int(move[1]) - 1) * 8
    print()
    if moveIdx >= 0:
        newBoard = makeMove(board, tokenToMove, oppositeToken, moveIdx)
        oldToken = tokenToMove
        xCount, oCount = newBoard.count("x"), newBoard.count("o")
        holder = tokenToMove
        tokenToMove = oppositeToken
        oppositeToken = holder
        possibleMoves = findPossibleMoves(newBoard, tokenToMove, oppositeToken)
        if len(possibleMoves) == 0:
            holder = tokenToMove
            tokenToMove = oppositeToken
            oppositeToken = holder
            possibleMoves = findPossibleMoves(newBoard, tokenToMove, oppositeToken)
            possibleMovesStr = "Possible moves for " + tokenToMove + ": " + str(possibleMoves)[1:-1]
            if len(possibleMoves) == 0:
                possibleMovesStr = ""
        else:
            possibleMovesStr = "Possible moves for " + tokenToMove + ": " + str(possibleMoves)[1:-1]
        
        board = newBoard
        
        print(f"{oldToken} plays to {moveIdx}")
        print(printBoard2D(newBoard, possibleMoves, moveIdx))
        print()
        print(f"{newBoard} {xCount}/{oCount}")
        print(possibleMovesStr)
    
# Rohith Yelisetty, pd 3, 2025