import sys; args = sys.argv[1:]

def setGlobals():
    global LOOKUP, EDGES, EDGESTOCORNERS, NEGAMAXCACHE
    
    LOOKUP = {}
    for i in range(64):
        LOOKUP[i] = [
            makeIndices(i, -8, -1, 0),
            makeIndices(i, 8, 1, 0),
            makeIndices(i, -1, 0, -1),
            makeIndices(i, 1, 0, 1),
            makeIndices(i, -9, -1, -1),
            makeIndices(i, -7, -1, 1),
            makeIndices(i, 7, 1, -1),
            makeIndices(i, 9, 1, 1)
        ]

    EDGES = {1, 2, 3, 4, 5, 6, 15, 23, 31, 39, 47, 55, 8, 16, 24, 32, 40, 48, 57, 58, 59, 60, 61, 62}
    EDGESTOCORNERS = {}
    for edge in EDGES:
        if edge // 8 == 0:
            EDGESTOCORNERS[edge] = [0, 1, 7, -1]
        elif edge // 8 == 7:
            EDGESTOCORNERS[edge] = [56, 1, 63, -1]
        elif edge % 8 == 0:
            EDGESTOCORNERS[edge] = [0, 8, 56, -8]
        else:
            EDGESTOCORNERS[edge] = [7, 8, 63, -8]
            
    NEGAMAXCACHE = {}

def makeIndices(moveidx, increment, hInc, wInc):
    indices = []
    currIdx = moveidx + increment
    currH, currW = moveidx // 8 + hInc, moveidx % 8 + wInc
    while 0 <= currIdx < 64 and 0 <= currW < 8 and 0 <= currH < 8:
        indices.append(currIdx)
        currIdx += increment
        currH += hInc
        currW += wInc
    return indices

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
        if val == ".":
            for movelist in LOOKUP[idx]:
                if findMoveHelper(boardList, playToken, oppositeToken, movelist) != -1:
                    possibleMoves.add(idx)
                    break
    return possibleMoves - {-1}

def findMoveHelper(board, token, oppositeToken, movelist):
    move = False
    for idx in movelist:
        val = board[idx]
        if val == oppositeToken:
            move = True
        elif move and val == token:
            return idx
        else: return -1
    return -1

def makeMove(board, tokenToMove, oppositeToken, moveIdx):
    boardList = list(board)
    boardList[moveIdx] = tokenToMove
    piecesToChange = []
    for movelist in LOOKUP[moveIdx]:
        piecesToChange +=  makeMoveHelper(boardList, tokenToMove, oppositeToken, movelist)
    for move in piecesToChange:
        boardList[move] = tokenToMove
    return "".join(boardList)

def makeMoveHelper(board, token, oppositeToken, movelist):
    tempPieces = []
    if len(movelist) == 0: return []
    currIdx = movelist[0]
    for idx in movelist:
        currIdx = idx
        val = board[idx]
        if val == oppositeToken:
            tempPieces.append(idx)
        else:
            break
    if board[currIdx] == token:
        return tempPieces
    return []

def quickMove(brd, tkn):
    opp = "o" if tkn == "x" else "x"
    poss = findPossibleMoves(brd, tkn, opp)
    safeEdges = set()
    finalPoss = set()
    cXsets = set()
    for pos in poss:
        newBrd = makeMove(brd, tkn, opp, pos)
        if pos in {0, 7, 56, 63}:
            return pos
        if pos in EDGES:
            corInc = EDGESTOCORNERS[pos]
            curr = corInc[0]
            boole = True
            while curr < pos:
                if newBrd[curr] != tkn:
                    boole = False
                curr += corInc[1]
            if boole:
                safeEdges.add(pos)
                
            else:
                curr = corInc[2]
                boole = True
                while curr > pos:
                    if newBrd[curr] != tkn:
                        boole = False
                    curr += corInc[3]
                if boole:
                    safeEdges.add(pos)
        if (pos in {1, 8, 9} and brd[0] != tkn) or (pos in {6, 14, 15} and brd[7] != tkn) or (pos in {48, 49, 57} and brd[56] != tkn) or (pos in {54, 55, 62} and brd[63] != tkn):
            cXsets.add(pos)
        else:
            nextPosMoves = findPossibleMoves(newBrd, opp, tkn)
            finalPoss.add((len(nextPosMoves), pos))
            
    if len(safeEdges) != 0:
        return [*safeEdges][0]
    if len(finalPoss) != 0:
        return sorted([*finalPoss])[0][1]
    return [*cXsets][0]

def negamax(brd, tkn):
    eTkn = 'o' if tkn == 'x' else 'x'
    if "." not in brd: return [brd.count(tkn) - brd.count(eTkn)]
    poss = findPossibleMoves(brd, tkn, eTkn)
    if len(poss) == 0:
        ePoss = findPossibleMoves(brd, eTkn, tkn)
        if len(ePoss) == 0: return [brd.count(tkn) - brd.count(eTkn)]
        if (brd, eTkn) in NEGAMAXCACHE: 
            eNM = NEGAMAXCACHE[(brd, eTkn)]
        else:
            eNM = negamax(brd, eTkn)
            NEGAMAXCACHE[(brd, eTkn)] = eNM
        return [-eNM[0]] + eNM[1:] + [-1]
    
    bestSoFar = [-65]
    for mv in poss:
        newBrd = makeMove(brd, tkn, eTkn, mv)
        if (newBrd, tkn) in NEGAMAXCACHE:
            nm = NEGAMAXCACHE[(newBrd, tkn)]
        else:
            nm = negamax(newBrd, eTkn)
            NEGAMAXCACHE[(newBrd, tkn)] = nm
        if -nm[0] > bestSoFar[0]: bestSoFar = [-nm[0]] + nm[1:] + [mv]
    return bestSoFar
    
def main():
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
        for idx, arg in enumerate(args):
            if len(arg) == 1:
                args[idx] = "_" + arg
        movesStr = "".join(args)
        moves = [movesStr[i : i + 2] for i in range(0, len(movesStr), 2)]
    print(moves)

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
        elif move[0] == "_":
            moveIdx = int(move[1])
        else:
            moveIdx = (ord(move[0].lower()) - ord("a")) + (int(move[1]) - 1) * 8
        print()
        if moveIdx >= 0:
            print(moveIdx)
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
            
    if findPossibleMoves(board, "x", "o") or findPossibleMoves(board, "o", "x"):
        qm = quickMove(board, tokenToMove)
        print(f"My preferred move is: {qm}")
        if board.count(".") <= 10:
            best = negamax(board, tokenToMove)
            print(f"Min score: {best[0]}; move sequence: {best[1:]}")
            
    
setGlobals()
if __name__ == "__main__": main()

# Rohith Yelisetty, pd 3, 2025