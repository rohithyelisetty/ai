import sys; args = sys.argv[1:]

def printBoard2D(board, possibleMoves):
    boardList = list(board)
    for move in possibleMoves:
        boardList[move] = "*"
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

board = "." * 27 + "ox......xo" + "." * 27
tokenToMove = "x"
xCount = 2
oCount = 2

if args:
    if len(args[0]) == 64:
        board = args[0].lower()
        xCount = board.count("x")
        oCount = board.count("o")
        tokenToMove = "x" if (xCount + oCount) % 2 == 0 else "o"
    elif len(args[0]) == 1:
        tokenToMove = args[0].lower()
    if len(args) > 1 and len(args[1]) == 1:
        tokenToMove = args[1].lower()

oppositeToken = "o" if tokenToMove == "x" else "x"

possibleMoves = findPossibleMoves(board, tokenToMove, oppositeToken)
if len(possibleMoves) == 0:
    possibleMovesStr = "No moves possible"
else:
    possibleMovesStr = "Possible moves for " + tokenToMove + ": " + str(possibleMoves)[1:-1]
print(printBoard2D(board, possibleMoves)) 
print()
print(f"{board} {xCount}/{oCount}")
print(possibleMovesStr)

# Rohith Yelisetty, pd 3, 2025