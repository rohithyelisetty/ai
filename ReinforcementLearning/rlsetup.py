import sys; args = sys.argv[1:]
import math

def findWidth(length):
    sqrt_length = int(math.sqrt(length))
    for i in range(sqrt_length, 0, -1):
        if length % i == 0:
            return length // i
        
def getInitialEdges(vertex, width, vCount):
    edges = set()
    vMod = vertex % width
    if vertex >= width:
        edges.add((vertex, vertex - width))
    if vertex < vCount - width:
        edges.add((vertex, vertex + width))
    if vMod != width - 1:
        edges.add((vertex, vertex + 1))
    if vMod != 0:
        edges.add((vertex, vertex - 1))
    return edges
        
def graphDirG(size, width):
    global dirToSym
    dirToSym = {'UR': 'V', 'UDR': 'W', 'DR': 'S', 'DRL': 'T', 'DL': 'E', 'UDL': 'F', 'UL': 'M', 'URL': 'N', 'UDRL': '+', 'R': 'R', 'L': 'L', 'U': 'U', 'D': 'D', '': '.', 'RL': '-', 'UD': '|'}
    graph = {}
    overallEdges = set()
    for i in range(size):
        edges = getInitialEdges(i, width, size)
        graph[i] = {'nbrs': {v1 for v1, v2 in edges}.union({v2 for v1, v2 in edges}) - {i}}
        overallEdges.update(edges)
    graph['edges'] = overallEdges
    graph['rwd'] = 12
    graph['width'] = width
    graph['vertices'] = {i for i in range(size)}
    graph['vertexProps'] = {}
    nbrs = {}
    nbrsSym = {}
    for vertex in graph['vertices']:
        nbrs[vertex] = []
        if isinstance(vertex, int):
            vMod = vertex % width
            if vertex >= width:
                nbrs[vertex] = [(vertex - width, "U")]
                nbrsSym[(vertex, "U")] = vertex - width
            if vertex < size - width:
                nbrs[vertex].append((vertex + width, "D"))
                nbrsSym[(vertex, "D")] = vertex + width
            if vMod != width - 1:
                nbrs[vertex].append((vertex + 1, "R"))
                nbrsSym[(vertex, "R")] = vertex + 1
            if vMod != 0:
                nbrs[vertex].append((vertex - 1, "L"))
                nbrsSym[(vertex, "L")] = vertex - 1
    return graph, nbrs, nbrsSym

def setImpliedR(graph, arg):
    graph['rwd'] = int(arg)
    return graph

def setVertR(graph, arg):
    vertex = int(arg.split(":")[0])
    prop = int(arg.split(":")[1])
    graph['vertexProps'][vertex] = prop
    return graph

def vertR(graph, arg):
    graph['vertexProps'][int(arg)] = graph['rwd']
    return graph

def graphDirR(graph, arg):
    if arg[0] == ":":
        return setImpliedR(graph, arg[1:])
    if ":" in arg:
        return setVertR(graph, arg)
    return vertR(graph, arg)

def graphDirB(graph, arg):
    dirToDirs = {'N': 'U', "E": 'R', 'S': 'D', 'W': 'L'}
    if arg[-1].isdigit():
        dirs = ['U', 'R', 'D', 'L']
        vertEnd = len(arg)
    else:
        vertEnd = 0
        dirs = []
        for i in range(len(arg) - 1, -1, -1):
            if arg[i].isdigit():
                vertEnd = i + 1
                break
            else:
                dirs.append(dirToDirs[arg[i]])
    vert = int(arg[:vertEnd])
    edgesAdd = set()
    edgesRemove = set()
    for dire in dirs:
        if (vert, dire) not in nbrsSym:
            continue
        oppVert = nbrsSym[(vert, dire)]
        if (vert, oppVert) in graph['edges']:
            edgesRemove.add((vert, oppVert))
            edgesRemove.add((oppVert, vert))
        else:
            edgesAdd.add((vert, oppVert))
            edgesAdd.add((oppVert, vert))
    for v1, v2 in edgesAdd:
        graph['edges'].add((v1, v2))
        graph[v1]['nbrs'].add(v2)
    for v1, v2 in edgesRemove:
        graph['edges'].remove((v1, v2))
        graph[v1]['nbrs'].remove(v2)
    return graph

def findMaxRwd(graph, vertex):
    if vertex in graph['vertexProps']:
        return graph['vertexProps'][vertex]
    maxRwd = 0
    for nbr in graph[vertex]['nbrs']:
        m = bfsFindMax(graph, nbr)
        if m > maxRwd:
            maxRwd = m
    return maxRwd

def bfsFindMax(graph, start):
    maxRwd = 0
    if start in graph['vertexProps']:
        return graph['vertexProps'][start]
    visited = set()
    parseMe = [(start, 1)]
    while parseMe:
        vertex, dist = parseMe.pop(0)
        if vertex in graph['vertexProps']:
            if graph['vertexProps'][vertex] > maxRwd:
                maxRwd = graph['vertexProps'][vertex]
            continue
        for nbr in graph[vertex]['nbrs']:
            if (vertex, nbr) in visited:
                continue
            parseMe.append((nbr, dist + 1))
            visited.add((vertex, nbr))
    return maxRwd

def findMaxRwdDirs(graph):
    for vertex in graph['vertices']:
        if vertex in graph['vertexProps']:
            graph[vertex]['sym'] = "*"
            continue
        shortestLen = 1000
        symStr = ""
        maxReward = findMaxRwd(graph, vertex)
        for nbr, sym in nbrs[vertex]:
            if nbr not in graph[vertex]['nbrs']:
                continue
            close = bfsMax(graph, nbr, maxReward)
            if close == shortestLen:
                symStr += sym
            if close < shortestLen:
                symStr = sym
                shortestLen = close
        realStr = ("U" if "U" in symStr else "") + ("D" if "D" in symStr else "") + \
                    ("R" if "R" in symStr else "") + ("L" if "L" in symStr else "")
        graph[vertex]['sym'] = dirToSym[realStr]
    return graph
        
def bfsMax(graph, start, maxReward):
    visited = set()
    parseMe = [(start, 1)]
    while parseMe:
        vertex, dist = parseMe.pop(0)
        if vertex in graph['vertexProps']:
            if graph['vertexProps'][vertex] == maxReward:
                return dist
            else:
                continue
        for nbr in graph[vertex]['nbrs']:
            if (vertex, nbr) in visited:
                continue
            parseMe.append((nbr, dist + 1))
            visited.add((vertex, nbr))
    return 10000

def findMaxAvgRwd(graph, vertex):
    if vertex in graph['vertexProps']:
        return graph['vertexProps'][vertex]
    maxAvgRwd = 0
    for nbr in graph[vertex]['nbrs']:
        m = bfsFindMaxAvg(graph, nbr)
        if m > maxAvgRwd:
            maxAvgRwd = m
    return maxAvgRwd

def bfsFindMaxAvg(graph, start):
    maxAvgRwd = 0
    if start in graph['vertexProps']:
        return graph['vertexProps'][start]
    visited = set()
    parseMe = [(start, 1)]
    while parseMe:
        vertex, dist = parseMe.pop(0)
        if vertex in graph['vertexProps']:
            if (avg := graph['vertexProps'][vertex]/dist) > maxAvgRwd:
                maxAvgRwd = avg
            continue
        for nbr in graph[vertex]['nbrs']:
            if (vertex, nbr) in visited:
                continue
            parseMe.append((nbr, dist + 1))
            visited.add((vertex, nbr))
    return maxAvgRwd

def findMaxAvgDirs(graph):
    for vertex in graph['vertices']:
        if vertex in graph['vertexProps']:
            graph[vertex]['sym'] = "*"
            continue
        symStr = ""
        maxReward = findMaxAvgRwd(graph, vertex)
        for nbr, sym in nbrs[vertex]:
            if nbr not in graph[vertex]['nbrs']:
                continue
            if bfsMaxAvg(graph, nbr, maxReward):
                symStr += sym
        realStr = ("U" if "U" in symStr else "") + ("D" if "D" in symStr else "") + \
                    ("R" if "R" in symStr else "") + ("L" if "L" in symStr else "")
        graph[vertex]['sym'] = dirToSym[realStr]
    return graph

def bfsMaxAvg(graph, start, maxAvgRwd):
    visited = set()
    parseMe = [(start, 1)]
    while parseMe:
        vertex, dist = parseMe.pop(0)
        if vertex in graph['vertexProps']:
            if graph['vertexProps'][vertex]/dist == maxAvgRwd:
                return True
            else:
                continue
        for nbr in graph[vertex]['nbrs']:
            if (vertex, nbr) in visited:
                continue
            parseMe.append((nbr, dist + 1))
            visited.add((vertex, nbr))
    return False
        
def parseArgs(args):
    global nbrs, nbrsSym
    qType = 1
    size = int(args[0])
    args.pop(0)
    if args and args[0].isdigit():
        width = int(args[0])
        args.pop(0)
    else:
        width = findWidth(size)
    graph, nbrs, nbrsSym = graphDirG(size, width)
    for arg in args:
        if arg[0] == "R" or arg[0] == "r":
            graph = graphDirR(graph, arg[1:])
        if arg[0] == "B" or arg[0] == "b":
            graph = graphDirB(graph, arg[1:])
        if arg[0] == "G":
            if arg[1] == "0":
                qType = 0
            if arg[1] == "1":
                qType = 0
    if qType == 0:
        graph = findMaxRwdDirs(graph)
    if qType == 1:
        graph = findMaxAvgDirs(graph)
    return graph

def display2D(str, width):
    return "\n".join([str[i:i+width] for i in range(0, len(str), width)])

def main():
    graph = parseArgs(args)
    fullStr = "".join(graph[i]['sym'] for i in graph['vertices'])
    print(display2D(fullStr, graph['width']))

if __name__ == '__main__':
    main()

# Rohith Yelisetty, pd 3, 2025