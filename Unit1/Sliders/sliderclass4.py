def neighbors_lookup(length):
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

def neighbors(puzzle):
    nbrs = []
    idx = puzzle.index("_")
    for i in neighbor_list[idx]:
        nbrs.append(neighbor_swap(puzzle, idx, i))
    return nbrs
    
def neighbor_swap(puzzle, empty, swap):
    puzzle = list(puzzle)
    puzzle[empty], puzzle[swap] = puzzle[swap], puzzle[empty]
    return "".join(puzzle)

def BFS(start):    
    parseMe = [start]
    dctSeen = {start: (0, "", 0)}
    
    maxLevel = 0
    while parseMe:
        node = parseMe.pop(0)
        nbrs = neighbors(node)
        for nbr in nbrs:
            if nbr not in dctSeen:
                parseMe.append(nbr)
                if (level := dctSeen[node][0] + 1) > maxLevel:
                    maxLevel = level
                mark = 0
                parentCount = 0
                for nbrnbr in neighbors(nbr):
                    if nbrnbr in dctSeen and dctSeen[nbrnbr][0] < level:
                        parentCount += 1
                if dctSeen[node][2] == 1 or parentCount > 1:
                    mark = 1
                dctSeen[nbr] = (level, node, mark)
    return dctSeen, maxLevel

def dctExplode(dctSeen, maxLevel):
    parsed = [0 for i in range(maxLevel + 1)]
    for key in dctSeen:
        if dctSeen[key][2] == 0:
            parsed[dctSeen[key][0]] += 1
    return parsed

start_puzzle = "1234_5678"
w = 3
neighbor_list = neighbors_lookup(len(start_puzzle))
dctSeen, maxLevel = BFS(start_puzzle)
print(dctExplode(dctSeen, maxLevel))
# Rohith Yelisetty, pd 3, 2025