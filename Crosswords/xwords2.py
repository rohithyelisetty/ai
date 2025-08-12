import sys; args = sys.argv[1:]

# Takes in the board and displays it in a 2D format
def display2D(board):
    if board == "":
        return
    for i in range(h):
        for j in range(w):
            print(board[i * w + j], end = "")
        print()
        
def readIn(wordsList):
    wordDict = {}
    for word in wordsList:
        if len(word) in wordDict:
            wordDict[len(word)].add(word)
        else:
            wordDict[len(word)] = {word}
    return wordDict

# Takes in all the args (h, w, blocking, words, and the starting words) and returns the starting words as a list of tuples
# while storing the other variables in global variables
def parseArgs(args):
    global h, w, blocking, dicti, words
    dicti = open(args[0]).read().splitlines()
    words = readIn(dicti)
    args.pop(0)
    hw = args[0].split("x")
    h, w = int(hw[0]), int(hw[1])
    blocking = int(args[1])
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
    psbls = []
    for i in range(len(board)):
        if board[i] == "-" and board[len(board) - i - 1] == "-":
            dist = antiClump(board, i)
            psbls.append((dist, i))
    order = sorted(psbls)[::-1]
    return order

def antiClump(board, idx):
    rightStr = board[idx : idx + (w - idx % w)]
    leftStr = board[idx: idx - idx % w - 1: -1]
    upStr = board[idx: -1: -w]
    downStr = board[idx: len(board): w]
    rightHash = rightStr.index("#") if "#" in rightStr else len(rightStr)
    leftHash = leftStr.index("#") if "#" in leftStr else len(leftStr)
    upHash = upStr.index("#") if "#" in upStr else len(upStr)
    downHash = downStr.index("#") if "#" in downStr else len(downStr)
    return min(rightHash, leftHash) + min(upHash, downHash)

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
                    return "NO"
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
                    return "NO"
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
                    return "NO"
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
                    return "NO"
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
    psbls = [idx for dist, idx in findBlockPsbls(board)]
    for idx in psbls:
        newBoard = placeWord(board, "#", idx // w, idx % w, "H")
        newBoard = rotateInitialBlock(newBoard)
        if newBoard == "NO":
            continue
        newBoard = tooSmall(newBoard)
        if newBoard == "NO":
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

def matchWords(board, idxs, wordsUsed):
    wordCom = [(idx, id) for id, idx in enumerate(idxs) if board[idx] != "-"]
    for word in words[len(idxs)]:
        wordTest = word.upper()
        if wordTest not in wordsUsed:
            boole = True
            wordTest = word.upper()
            for idx, id in wordCom:
                boole = True
                for idx, id in wordCom:
                    if board[idx] != wordTest[id]:
                        boole = False
            if boole:
                wordsUsed.add(wordTest)
                return placeWord(board, wordTest.upper(), idxs[0] // w, idxs[0] % w, "H"), wordsUsed
    return "RERUN", "NOW"

def calcScore(board, wordsToPlace):
    score = 0
    for lens in wordsToPlace:
        for word in wordsToPlace[lens]:
            boardStr = "".join([board[idx] for idx in word])
            if "-" not in boardStr and boardStr.lower() in words[lens]:
                score += lens
    return score

def makeLookup(words):
    organized = {}
    for lens in words:
        for word in words[lens]:
            for idx, let in enumerate(word):
                if (idx, let.upper(), lens) in organized:
                    organized[(idx, let.upper(), lens)].add(word)
                else:
                    organized[(idx, let.upper(), lens)] = {word}
    return organized

def findHorizWords(board):
    shorts = {}
    newBoard = ""
    board = list(board)
    for idx, val in enumerate(board):
        if val != "#":
            newBoard += "-"
        else:
            newBoard += "#"
    newBoard = list(newBoard)
    while newBoard.count("-") > 0:
        idx = newBoard.index("-")
        word = [idx]
        newBoard[idx] = "0"
        length = 1
        while idx % w + length < w and newBoard[idx + length] == "-":
            word.append(idx + length)
            newBoard[idx + length] = "0"
            length += 1
        if length in shorts:
            shorts[length].append(word)
        else:
            shorts[length] = [word]
    return shorts

def findVertWords(board):
    shorts = {}
    newBoard = ""
    board = list(board)
    for idx, val in enumerate(board):
        if val != "#":
            newBoard += "-"
        else:
            newBoard += "#"
    newBoard = list(newBoard)
    while newBoard.count("-") > 0:
        idx = newBoard.index("-")
        word = [idx]
        newBoard[idx] = "0"
        length = 1
        while idx + length * w < len(board) and newBoard[idx + length * w] == "-":
            word.append(idx + length * w)
            newBoard[idx + length * w] = "0"
            length += 1
        if length in shorts:
            shorts[length].append(word)
        else:
            shorts[length] = [word]
    return shorts

def getWordsfromIdx(board, wordsUsedHoriz, wordsUsedVert):
    wordsIdxsHoriz = [idxs for lens in wordsUsedHoriz for idxs in wordsUsedHoriz[lens]]
    wordsIdxsVert = [idxs for lens in wordsUsedVert for idxs in wordsUsedVert[lens]]
    idxToWords = {}
    for idx in range(len(board)):
        idxToWords[idx] = [[], []]
    for idxs in wordsIdxsHoriz:
        for idx in idxs:
            idxToWords[idx][0] = idxs
    for idxs in wordsIdxsVert:
        for idx in idxs:
            idxToWords[idx][1] = idxs
    return idxToWords

def findWordsToPlace(board, wordsToPlace):
    wordsToAdd = []
    wordsPlaced = set()
    for lens in wordsToPlace:
        for idxs in wordsToPlace[lens]:
            boardStr = "".join([board[idx] for idx in idxs])
            if '-' not in boardStr:
                wordsPlaced.add(boardStr)
            else:
                wordsToAdd.append((idxs, "H" if idxs[1] - idxs[0] == 1 else "V"))
    return wordsToAdd, wordsPlaced

def mergeDicts(dict1, dict2):
    finalDict = {}
    for key in dict1:
        finalDict[key] = dict1[key]
    for key in dict2:
        if key in finalDict:
            finalDict[key] = [*finalDict[key], *dict2[key]]
        else:
            finalDict[key] = dict2[key]
    return finalDict

def findInitialPsbls(board, wordsToPlace, orgWords):
    idxPsbls = {}
    wordPsbls = {}
    for idx in range(len(board)):
        if board[idx] == "-":
            idxPsbls[idx] = set()
    for lens in wordsToPlace:
        for idxs in wordsToPlace[lens]:
            wordCom = [(idx, id) for id, idx in enumerate(idxs) if board[idx] != "-"]
            if len(wordCom) != lens:
                possWords = set()
                for idx, id in wordCom:
                    if (id, board[idx], lens) not in orgWords:
                        break
                    if not possWords:
                        possWords = orgWords[(id, board[idx], lens)]
                    else:
                        possWords = possWords.intersection(orgWords[(id, board[idx], lens)])
                        if not possWords:
                            break
                if not possWords:
                    possWords = words[lens]
                wordPsbls[(idxs[0], idxs[-1], idxs[1] - idxs[0])] = possWords
                for word in possWords:
                    for id, idx in enumerate(idxs):
                        if idx in idxPsbls:
                            idxPsbls[idx].add(word[id])
    return idxPsbls, wordPsbls

def orderWords(wordPsbls):
    bestLen = 100000
    bestWord = ()
    bestOrient = ""
    bestPoss = set()
    wordLength = 0
    for word in wordPsbls:
        if len(wordPsbls[word]) < bestLen:
            bestLen = len(wordPsbls[word])
            bestWord = word
            bestPoss = wordPsbls[word]
            bestOrient = "H" if word[2] == 1 else "V"
            wordLength = ((word[1] - word[0]) // word[2]) + 1
    return bestWord[0], bestOrient, bestPoss, bestLen, wordLength, [idx for idx in range(bestWord[0], bestWord[1] + 1, bestWord[2])]

def orderIdxs(idxPsbls):
    bestLen = 100000
    bestIdx = -1
    bestPoss = set()
    for idx in idxPsbls:
        if len(idxPsbls[idx]) < bestLen:
            bestLen = len(idxPsbls[idx])
            bestIdx = idx
            bestPoss = idxPsbls[idx]
    return bestIdx, "H", bestPoss, bestLen

def updatePsbls(board, idxPsbls, wordPsbls, idxsAffected, wordsAffected, orgWords):
    newPsblsIdx = {}
    newPsblsWord = {}
    for idx in idxPsbls:
        if board[idx] == "-":
            newPsblsIdx[idx] = set()
            if idx not in idxsAffected:
                newPsblsIdx[idx] = {*idxPsbls[idx]}
    for word in wordPsbls:
        boardStr = "".join([board[idx] for idx in range(word[0], word[1] + 1, word[2])])
        if "-" in boardStr:
            newPsblsWord[word] = set()
            if word not in wordsAffected:
                newPsblsWord[word] = {*wordPsbls[word]}
    for word in wordsAffected:
        if word in newPsblsWord:
            idxs = [idx for idx in range(word[0], word[1] + 1, word[2])]
            wordCom = [(idx, id) for id, idx in enumerate(idxs) if board[idx] != "-"]
            possWords = set()
            for idx, id in wordCom:
                if (id, board[idx], len(idxs)) not in orgWords:
                    possWords = set()
                    break
                if not possWords:
                    possWords = orgWords[(id, board[idx], len(idxs))]
                else:
                    possWords = possWords.intersection(orgWords[(id, board[idx], len(idxs))])
                    if not possWords:
                        break
            if not possWords:
                possWords = words[len(idxs)]
            newPsblsWord[word] = possWords
            for word in possWords:
                for id, idx in enumerate(idxs):
                    if idx in newPsblsIdx and idx in idxsAffected:
                        newPsblsIdx[idx].add(word[id])
    return newPsblsIdx, newPsblsWord

def checkValid(board, wordsToPlace, orgWords):
    for lens in wordsToPlace:
        for word in wordsToPlace[lens]:
            boardStr = "".join([board[idx] for idx in word])
            if "-" not in boardStr and boardStr.lower() not in words[lens]:
                return True
            possWords = words[lens]
            wordCom = [(idx, id) for id, idx in enumerate(word) if board[idx] != "-"]
            for idx, id in wordCom:
                if (id, board[idx], lens) not in orgWords:
                    return True
                possWords = possWords.intersection(orgWords[(id, board[idx], lens)])
                if not possWords:
                    return True
    return False

def checkDupes(board, wordsToPlace):
    wordsUsed = set()
    for lens in wordsToPlace:
        for idxs in wordsToPlace[lens]:
            boardStr = "".join([board[idx] for idx in idxs])
            if "-" not in boardStr:
                if boardStr in wordsUsed:
                    return True
                wordsUsed.add(boardStr)
    return False

def bruteForceCreate(board, mergeWords, orgWords, idxToWords, oIPsbls, oWPsbls, iAf, wAf, iSc):
    global bestScore
    if checkDupes(board, mergeWords):
        return ""
    idxPsbls, wordPsbls = updatePsbls(board, oIPsbls, oWPsbls, iAf, wAf, orgWords)
    if checkValid(board, mergeWords, orgWords):
        return ""
    if board.count("-") == 0:
        return board
    bestIdx, bestOIdx, bestPIdx, bestLIdx = orderIdxs(idxPsbls)
    bestWord, bestOWord, bestPWord, bestLWord, wordLength, wordIdxes = orderWords(wordPsbls)
    if wordLength * bestLIdx < bestLWord:
        bestOption = bestIdx
        bestPoss = bestPIdx
        bestOrient = bestOIdx
        best = "IDX"
    else:
        bestOption = bestWord
        bestPoss = bestPWord
        bestOrient = bestOWord
        best = "WORD"
    
    for opt in bestPoss:
        newBoard = placeWord(board, opt.upper(), bestOption // w, bestOption % w, bestOrient)
        score = calcScore(newBoard, mergeWords)
        if score > bestScore and score > iSc:
            bestScore = score
            display2D(newBoard)
        if best == "IDX":
            wBH = idxToWords[bestOption][0]
            wBV = idxToWords[bestOption][1]
            wAf = {(wBH[0], wBH[-1], wBH[1] - wBH[0]), (wBV[0], wBV[-1], wBV[1] - wBV[0])}
            iAf = {idx for idx in wBH}.union({idx for idx in wBV})
        if best == "WORD":
            wAf = set()
            iAf = set()
            for idx in wordIdxes:
                wB = idxToWords[idx][1] if bestOrient == "H" else idxToWords[idx][0]
                wAf.add((wB[0], wB[-1], wB[1] - wB[0]))
                iAf = iAf.union({idx for idx in wB})
        result = bruteForceCreate(newBoard, mergeWords, orgWords, idxToWords, idxPsbls, wordPsbls, iAf, wAf, iSc)
        if result:
            return result
    return ""

def main():
    global bestScore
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
    print()

    horizWords = findHorizWords(board)
    baseBoard = "".join([*list(board)])
    wordsUsed = set()
    for lens in horizWords:
        for idxs in horizWords[lens]:
            baseBoard, wordsUsed = matchWords(baseBoard, idxs, wordsUsed)
    display2D(baseBoard)
    print()
    
    organizeWords = makeLookup(words)
    vertWords = findVertWords(board)
    mergeWords = mergeDicts(horizWords, vertWords)
    idxToWords = getWordsfromIdx(board, horizWords, vertWords)
    initialScore = calcScore(baseBoard, mergeWords)
    bestScore = initialScore
    if w < 17:
        idxPsbls, wordPsbls = findInitialPsbls(board, mergeWords, organizeWords)
        board = bruteForceCreate(board, mergeWords, organizeWords, idxToWords, idxPsbls, wordPsbls, set(), set(), initialScore)
        display2D(board)
    
if __name__ == "__main__": main()

# Rohith Yelisetty, pd 3, 2025