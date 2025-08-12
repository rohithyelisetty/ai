import sys; args = sys.argv[1:]
import time

def lookUpTable(word):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    return {word[:idx] + a + word[idx + 1:] for idx in range(len(word)) for a in alphabet}

def makeGraph(wordDct, linesOfFile):
    edgeCount = 0
    degCounts = []
    linesOfFileSet = set(linesOfFile)
    for li in linesOfFile:
        lookUp = lookUpTable(li)
        wordDct[li] = lookUp.intersection(linesOfFileSet) - {li}
        liEl = len(wordDct[li])
        edgeCount += liEl
        degCounts.append(liEl)
    return edgeCount // 2, degCounts

def getDegrees(degreesList):
    degCounts = [0] * (max(degreesList) + 1)
    for deg in degreesList:
        degCounts[deg] += 1
    return degCounts

def getSecondDegree(degCt, wordCt):
    if 0 in degCt: degCt.remove(0)
    deg = len(degCt) - 2
    for key in wordCt:
        if len(wordCt[key]) == deg: return key
        
def getConnections(wordCt):
    setSeen = set()
    k_counts = {"2": 0, "3": 0, "4": 0}
    connectionSizes = set()
    for key in wordCt:
        if key not in setSeen:
            currconnection = [key]
            parseMe = [key]
            ptr = 0
            while ptr < len(parseMe):
                curr = parseMe[ptr]
                ptr += 1
                setSeen.add(curr)
                for nbr in wordCt[curr]:
                    if nbr not in setSeen:
                        currconnection.append(nbr)
                        parseMe.append(nbr)
                        setSeen.add(nbr)
            lenCurr = len(currconnection)
            connectionSizes.add(lenCurr)
            if 2 <= lenCurr <= 4: edgeCt = sum([len(wordCt[key]) for key in currconnection])
            if lenCurr == 2:
                k_counts["2"] += 1
            elif lenCurr == 3 and edgeCt ==  6:
                k_counts["3"] += 1
            elif lenCurr == 4 and edgeCt == 12:
                k_counts["4"] += 1
    return connectionSizes, k_counts

def farthest(wordCt, start):
    dctSeen = set()
    parseMe = [start]
    curr = ""
    ptr = 0
    while ptr < len(parseMe):
        curr = parseMe[ptr]
        ptr += 1
        dctSeen.add(curr)
        for nbr in wordCt[curr]:
            if nbr not in dctSeen:
                parseMe.append(nbr)
                dctSeen.add(nbr)
    return curr

def pathToStart(dct, goal, start):
    finalPath = [goal]
    parent = dct[goal]
    while parent != start:
        finalPath = [parent] + finalPath
        parent = dct[parent]
    return [start] + finalPath

def shortest(wordCt, start, goal):
    dctSeen = {start: ""}
    parseMe = [start]
    ptr = 0
    while ptr < len(parseMe):
        curr = parseMe[ptr]
        ptr += 1
        for nbr in wordCt[curr]:
            if nbr not in dctSeen:
                parseMe.append(nbr)
                dctSeen[nbr] = curr
                if nbr == goal: return pathToStart(dctSeen, goal, start)
    return []
    
def main():
    startTime = time.time()
    linesOfFile = open(args[0]).read().splitlines()
    wordDct = {}
    edgeCount, degreeCounts = makeGraph(wordDct, linesOfFile)
    degreesCount = getDegrees(degreeCounts)
    print("Word count: " + str(len(linesOfFile)))
    print("Edge count: " + str(edgeCount))
    print("Degree list: " + str(degreesCount)[1: -1].replace(",", ""))
    print("Construction time: " + "{:#.3g}".format(time.time() - startTime) + "s")
    
    if len(args) > 1:
        wordFirst, wordSecond = args[1], args[2]
        print("Second degree word: " + str(getSecondDegree(degreesCount, wordDct)))
        connectionCts, kCounts = getConnections(wordDct)
        print("Connected component size count: " + str(len(connectionCts)))
        print("Largest component size: " + str(max(connectionCts)))
        print("K2 count: " + str(kCounts["2"]))
        print("K3 count: " + str(kCounts["3"]))
        print("K4 count: " + str(kCounts["4"]))
        print("Neighbors: " + str(wordDct[wordFirst])[1: -1].replace(",", ""))
        print("Farthest: " + farthest(wordDct, wordFirst))
        print("Path: " + str(shortest(wordDct, wordFirst, wordSecond))[1: -1])
        
if __name__ == '__main__': main()

# Rohith Yelisetty, pd 3, 2025