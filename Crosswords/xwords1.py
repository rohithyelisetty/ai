import sys; args = sys.argv[1:]

# Takes in the board and displays it in a 2D format
def display2D(board):
    for i in range(h):
        for j in range(w):
            print(board[i * w + j], end = " ")
        print()
        
# Takes in all the args (h, w, blocking, words, and the starting words) and returns the starting words as a list of tuples
# while storing the other variables in global variables
def parseArgs(args):
    global h, w, blocking, words
    hw = args[0].split("x")
    h, w = int(hw[0]), int(hw[1])
    blocking = int(args[1])
    if len(args) > 2 and args[2].find(".txt") != -1:
        words = args[2]
        starting = 3
    else:
        words = None
        starting = 2
    startWords = []
    for i in range(starting, len(args)):
        sequence = args[i]
        orient = sequence[0].upper()
        splitInt = sequence.index("x")
        sR = int(sequence[1:splitInt])
        sequence = sequence[splitInt+1:]
        sC = -1
        word = ""
        for i in range(len(sequence)):
            if not sequence[i].isnumeric():
                sC = int(sequence[:i])
                word = sequence[i:].upper()
                break
        if word == "": word = "#"
        if sC == -1: sC = int(sequence)
        startWords.append((word, sR, sC, orient))
    return startWords
        
# Takes in the board and returns a set of all possible locations of blocking spaces
def findBlockPsbls(board):
    psbls = set()
    for i in range(len(board)):
        if board[i] == "-" and board[len(board) - i - 1] == "-":
            psbls.add(i)
    return psbls

# Takes in the board and updates all of the blocking spaces to include those that take in the inital blocking spaces
# and add in the sequences that are too small
def tooSmall(board):
    blocks = {i for i in range(len(board)) if board[i] == "#"}
    for idx in blocks:
        idxW = idx % w
        idxH = idx // w
        if idxW < 3:
            for i in range(idxW):
                board = placeWord(board, "#", idxH, i, "H")
        else:
            boole = False
            for i in range(idxW - 3, idxW):
                if board[idxH * w + i] == "#":
                    boole = True
                if boole and board[idxH * w + i] in {"-", "#"}:
                    board = placeWord(board, "#", idxH, i, "H")
                elif boole:
                    return "CANT"
        if idxW > w - 4:
            for i in range(idxW, w):
                board = placeWord(board, "#", idxH, i, "H")
        else:
            boole = False
            for i in range(idxW + 3, idxW, -1):
                if board[idxH * w + i] == "#":
                    boole = True
                if boole and board[idxH * w + i] in {"-", "#"}:
                    board = placeWord(board, "#", idxH, i, "H")
                elif boole:
                    return "CANT"
        if idxH < 3:
            for i in range(idxH):
                board = placeWord(board, "#", i, idxW, "H")
        else:
            boole = False
            for i in range(idxH - 3, idxH):
                if board[i * w + idxW] == "#":
                    boole = True
                if boole and board[i * w + idxW] in {"-", "#"}:
                    board = placeWord(board, "#", i, idxW, "H")
                elif boole:
                    return "CANT"
        if idxH > h - 4:
            for i in range(idxH, h):
                board = placeWord(board, "#", i, idxW, "H")
        else:
            boole = False
            for i in range(idxH + 3, idxH, -1):
                if board[i * w + idxW] == "#":
                    boole = True
                if boole and board[i * w + idxW] in {"-", "#"}:
                    board = placeWord(board, "#", i, idxW, "H")
                elif boole:
                    return "CANT"
    return board
            

# Takes in the board and rotates all the initial blocking spaces by 180 degrees and returns the new board
def rotateInitialBlock(board):
    boardList = list(board)
    for i in range(len(boardList)):
        if boardList[i] == "#":
            if boardList[len(board) - 1 - i] == "-" or boardList[len(board) - 1 - i] == "#":
                boardList[len(board) - 1 - i] = "#"
            else:
                return "NO"
    return "".join(boardList)

# Takes in all the info about a singular word and returns the board as a string after the word has been inputted
def placeWord(board, word, sR, sC, orient):
    boardList = list(board)
    if orient == "H":
        for i in range(len(word)):
            if boardList[sR * w + sC + i] == "-":
                boardList[sR * w + sC + i] = word[i]
    else:
        for i in range(len(word)):
            if boardList[sR * w + sC + i * w] == "-":
                boardList[sR * w + sC + i * w] = word[i]
    return "".join(boardList)

# Takes in the board and returns "TRUE" if the board is connected and returns a set of all the indices that are not connected
def boardConnected(board):
    visited = set()
    stack = []
    start = board.index("-")
    stack.append(start)

    while stack:
        current = stack.pop()
        visited.add(current)

        neighbors = []
        if current % w > 0:
            neighbors.append(current - 1)
        if current % w < w - 1:
            neighbors.append(current + 1)
        if current // w > 0:
            neighbors.append(current - w)
        if current // w < h - 1:
            neighbors.append(current + w)

        for neighbor in neighbors:
            if neighbor not in visited and board[neighbor] != "#":
                stack.append(neighbor)

    if len(visited) == len(board) - board.count("#"): return "TRUE"
    if len(visited) < len(board) - board.count("#") - len(visited):
        notCon = set()
        for idx in visited:
            if board[idx] == "-":
                notCon.add(idx)
        return notCon
    notCon = set()
    for idx, val in enumerate(board):
        if val == "-" and idx not in visited:
            notCon.add(idx)
    return notCon

# Goes thru all the possible blocking spaces and tries to place a word in each of them and then calls itself recursively
def bruteForce(board, numBlocks, blocking):
    if numBlocks == blocking:
        return board
    if numBlocks > blocking:
        return ""
    psbls = findBlockPsbls(board)
    for idx in psbls:
        newBoard = placeWord(board, "#", idx // w, idx % w, "H")
        newBoard = rotateInitialBlock(newBoard)
        if newBoard == "NO":
            continue
        newBoard = tooSmall(newBoard)
        if newBoard == "CANT":
            continue
        boardCon = boardConnected(newBoard)
        if boardConnected(newBoard) != "TRUE":
            for idx in boardCon:
                newBoard = placeWord(newBoard, "#", idx // w, idx % w, "H")
        newBoard = rotateInitialBlock(newBoard)
        if newBoard == "NO":
            continue
        result = bruteForce(newBoard, newBoard.count("#"), blocking)
        if result:
            return result
    return ""

def main():
    seeding = parseArgs(args)
    board = "".join(["-" for j in range(h) for i in range(w)])
    for word, sR, sC, orient in seeding:
        board = placeWord(board, word, sR, sC, orient)
    
    if blocking == len(board):
        board = "".join(["#" for j in range(h) for i in range(w)])
        display2D(board)
        return
    
    if blocking % 2 == 1:
        board = placeWord(board, "#", h // 2, w // 2, "H")
    
    board = rotateInitialBlock(board)
    board = tooSmall(board)
    boardCon = boardConnected(board)
    if boardCon != "TRUE":
        for idx in boardCon:
            board = placeWord(board, "#", idx // w, idx % w, "H")
    board = rotateInitialBlock(board)
    board = bruteForce(board, board.count("#"), blocking)
    display2D(board)

if __name__ == "__main__": main()

# Rohith Yelisetty, pd 3, 2025