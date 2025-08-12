import sys; args = sys.argv[1:]
import time
import math

def lookup_table(length, w):
    neighbors_all = []
    for i in range(length):
        nbrs = []
        if i % w != 0:
            nbrs.append(i - 1)
        if i % w != w - 1:
            nbrs.append(i + 1)
        if i - w >= 0:
            nbrs.append(i - w)
        if i + w < length:
            nbrs.append(i + w)
        neighbors_all.append(nbrs)
    return neighbors_all

def tileMD(start, goalData, tile, w):
    sTile = start.index(tile)
    gTile = goalData[tile]
    return abs(gTile[0] - sTile // w) + abs(gTile[1] - sTile % w)

def h(start, goalData, w):
    return sum([tileMD(start, goalData, tile, w) for tile in start if tile != "_"])

def condensePath(lstOfSteps, w):
    if not lstOfSteps: return "X"
    if len(lstOfSteps) == 1: return "G"
    pointer = lstOfSteps[0].index("_")
    stepstring = ""
    for step in lstOfSteps[1:]:
        newPointer = step.index("_")
        if newPointer - pointer == w:
            stepstring += "D"
        elif newPointer - pointer == -w:
            stepstring += "U"
        elif newPointer - pointer == 1:
            stepstring += "R"
        else:
            stepstring += "L"
        pointer = newPointer
    return stepstring

def pathToStart(parent, dct):
    finalPath = []
    while parent != "":
        finalPath = [parent] + finalPath
        parent = dct[parent]
    return finalPath

def count_inversions(pzl):
    puzzle = [*pzl]
    puzzle.remove("_")
    count = 0
    for i in range(len(puzzle)):
        for j in range(i + 1, len(puzzle)):
            if puzzle[j] > puzzle[i]:
                count += 1
    return count

def possible(start, goal, w):
    startinv = count_inversions(start)
    goalinv = count_inversions(goal)
    if (goalinv + goal.index("_") // w) % 2 == (startinv + start.index("_") // w) % 2:
        return True
    return False
    
def aStar(start, goal, w, lookup, goalData):
    if not possible(start, goal, w): return []
    if start == goal: return [goal]

    fval = h(start, goalData, w)
    openSet = [[] for i in range(fval, 100)]
    openSet[fval].append((start, "", start.index("_")))
    
    closedSet = {}
    while True:
        if len(openSet[fval]) == 0:
            fval += 2
        pzlData = openSet[fval].pop()
        pzl = pzlData[0]
    
        if pzl in closedSet: continue
        closedSet[pzl] = pzlData[1]
        if pzl == goal: return pathToStart(goal, closedSet)
        
        empty = pzlData[2]
        for nbrswap in lookup[empty]:
            puzzle = [*pzl]
            pE = puzzle[nbrswap]
            puzzle[empty], puzzle[nbrswap] = pE, puzzle[empty]
            nbr = "".join(puzzle)
            if nbr not in closedSet:
                row, col = goalData[pE]
                nbrMd = abs(row - empty // w) + abs(col - empty % w)
                pzlMd = abs(row - nbrswap // w) + abs(col - nbrswap % w)
                newF = fval + 1 + (nbrMd - pzlMd)
                openSet[newF].append((nbr, pzl, nbrswap))

def main():
    with open(args[0]) as f:
        pzlList = [line.strip() for line in f]
    goal = pzlList[0]
    w = 4
    goalData = {val : (idx // w, idx % w) for idx, val in enumerate(goal)}
    lookup = lookup_table(len(goal), w)
    for idx, pzl in enumerate(pzlList):
        starttime = time.perf_counter()
        path = condensePath(aStar(pzl, goal, w, lookup, goalData), w)
        print(str(idx) + ": " + pzl + " in len " + str(len(path)) + " " + "{:#.3g}".format(time.perf_counter() - starttime) + "s: " + path)

if __name__ == "__main__": main()

# Rohith Yelisetty, pd 3, 2025