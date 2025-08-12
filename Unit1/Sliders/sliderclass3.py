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

def get_height_width(length):
    sqrt_length = int(math.sqrt(length))
    for i in range(sqrt_length, 0, -1):
        if length % i == 0:
            height = i
            width = length // i
            return [height, width]

def BFS(start):    
    parseMe = [start]
    dctSeen = {start: 0}
    
    maxLevel = 0
    while parseMe:
        node = parseMe.pop(0)
        nbrs = neighbors(node)
        for nbr in nbrs:
            if nbr not in dctSeen:
                parseMe.append(nbr)
                if (level := dctSeen[node] + 1) > maxLevel:
                    maxLevel = level
                dctSeen[nbr] = level
    return dctSeen, maxLevel

def dctExplode(dctSeen, maxLevel):
    parsed = [0 for i in range(maxLevel + 1)]
    for key in dctSeen:
        parsed[dctSeen[key]] += 1
    return parsed

def findNodeType(dctSeen):
    lvlsDict = {"04":0,"03":0,"02":0,"13":0,"12":0,"11":0,"22":0,"21":0,"20":0,"31":0,"30":0,"40":0}
    for key in dctSeen:
        val = dctSeen[key]
        nbrs = neighbors(key)
        lvlAbv = 0
        lvlBlw = 0
        for nbr in nbrs:
            if dctSeen[nbr] < val:
                lvlAbv += 1
            if dctSeen[nbr] > val:
                lvlBlw += 1
        lvlsDict[str(lvlAbv)+str(lvlBlw)] += 1
    return lvlsDict

start_puzzle = "1352_8467"
w = 3
neighbor_list = neighbors_lookup(len(start_puzzle))
dctSeen, maxLevel = BFS(start_puzzle)
print(sum(dctExplode(dctSeen, maxLevel)))
ans = findNodeType(BFS("1352_8467")[0])
finSum = 0
for k in ans:
    finSum+=ans[k]
print(finSum)
# Rohith Yelisetty, pd 3, 2025