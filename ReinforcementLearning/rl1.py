import sys; args = sys.argv[1:]
import math

def setGlobals():
    global dirToSym
    dirToSym = {'SE': 'r', 'NSE': '>', 'NE': 'L', 'SW': '7', 'NW': 'J', 'SEW': 'v', 'NSW': '<', 'NEW': '^', 'NSEW': '+', 'E': 'E', 'W': 'W', 'N': 'N', 'S': 'S', '': '.', 'EW': '-', 'NS': '|'}

def findWidth(length):
    sqrt_length = int(math.sqrt(length))
    for i in range(sqrt_length, 0, -1):
        if length % i == 0:
            height = i
            width = length // i
            return height, width

def getInitialEdges(vertex, width, vCount):
    edgeStr = ""
    edges = set()
    vMod = vertex % width
    if vertex >= width:
        edges.add((vertex, vertex - width))
        edgeStr = "N"
    if vertex < vCount - width:
        edges.add((vertex, vertex + width))
        edgeStr += "S"
    if vMod != width - 1:
        edges.add((vertex, vertex + 1))
        edgeStr += "E"
    if vMod != 0:
        edges.add((vertex, vertex - 1))
        edgeStr += "W"
    return edges, edgeStr

def graphDirN(arg):
    graph = {}
    graph['type'] = "N"
    rwd = 12
    if "R" in arg:
        rStart = arg.index("R")+1
        rwd = int(arg[rStart:])
        arg = arg[:rStart - 1]
    if "W" in arg:
        wStart = arg.index("W")+1
        width = int(arg[wStart:])
        arg = arg[:wStart - 1]
    vCount = int(arg)
    for i in range(vCount):
        graph[i] = {'nbrs': set(), 'rwd': rwd, 'sym': ''}
    graph['edges'] = set()
    graph['rwd'] = rwd
    graph['vertices'] = {i for i in range(vCount)}
    graph['edgeProps'] = {}
    graph['vertexProps'] = {}
    return graph, {}, {}

def graphDirG(arg):
    graph = {}
    graph['type'] = "G"
    rwd = 12
    rStart = -1
    width = -1
    oGArg = arg
    if "R" in arg:
        rStart = arg.index("R")+1
        rwd = int(arg[rStart:])
        arg = arg[:rStart - 1]
    if "W" in arg:
        wStart = arg.index("W")+1
        width = int(arg[wStart:])
        arg = arg[:wStart - 1]
    vCount = int(arg)
    if width == 0:
        graph, nbrs, nbrsSym = graphDirN(oGArg)
        graph['width'] = 0
        graph['type'] = "G"
        return graph, nbrs, nbrsSym
    if width == -1:
        height, width = findWidth(vCount)
    else:
        height = vCount // width
    overallEdges = set()
    for i in range(vCount):
        edges, edgeStr = getInitialEdges(i, width, vCount)
        graph[i] = {'nbrs': {v1 for v1, v2 in edges}.union({v2 for v1, v2 in edges}) - {i}, 'rwd': rwd, 'sym': dirToSym[edgeStr], 'props': {}}
        overallEdges.update(edges)
    graph['edges'] = overallEdges
    graph['rwd'] = rwd
    graph['width'] = width
    graph['vertices'] = {i for i in range(vCount)}
    graph['edgeProps'] = {}
    graph['vertexProps'] = {}
    nbrs = {}
    nbrsSym = {}
    for vertex in graph:
        nbrs[vertex] = []
        if isinstance(vertex, int):
            vMod = vertex % width
            if vertex >= width:
                nbrs[vertex] = [(vertex - width, "N")]
                nbrsSym[(vertex, "N")] = vertex - width
            if vertex < vCount - width:
                nbrs[vertex].append((vertex + width, "S"))
                nbrsSym[(vertex, "S")] = vertex + width
            if vMod != width - 1:
                nbrs[vertex].append((vertex + 1, "E"))
                nbrsSym[(vertex, "E")] = vertex + 1
            if vMod != 0:
                nbrs[vertex].append((vertex - 1, "W"))
                nbrsSym[(vertex, "W")] = vertex - 1
    return graph, nbrs, nbrsSym

def vDir(arg, graph):
    rwd = -1
    block = False
    if "B" in arg:
        block = True
        arg = arg.replace("B", "")
    if "R" in arg:
        index = arg.index("R")
        rwd = arg[index:]
        if rwd != "R":
            rwd = int(rwd[1:])
        else:
            rwd = graph['rwd']
        arg = arg[:index]
    vscls = arg
    verticesChanged = vslcsSplitVert(vscls, len(graph['vertices']))
    if block:
        internalEdges, externalEdges, graph = findIntExtEdges(verticesChanged, graph)
        edgesToAdd = set()
        for vertex in verticesChanged:
            for nbr, sym in nbrs[vertex]:
                if (vertex, nbr) not in externalEdges and (vertex, nbr) not in internalEdges:
                    graph[vertex]['nbrs'].add(nbr)
                    edgesToAdd.add((vertex, nbr))
                if (nbr, vertex) not in externalEdges and (nbr, vertex) not in internalEdges:
                    graph[nbr]['nbrs'].add(vertex)
                    edgesToAdd.add((nbr, vertex))
        graph['edges'].update(edgesToAdd)
        graph['edges'] -= externalEdges
    if rwd != -1:
        for vertex in verticesChanged:
            graph['vertexProps'][vertex] = {'rwd': rwd}
    return graph

def vslcsSplitVert(stri, vCount):
    slices = stri.split(",")
    verticesToChange = set()
    vList = [i for i in range(vCount)]
    for slice in slices:
        if ":" in slice:
            if slice.count(":") == 1:
                vertices = []
                start, end = slice.split(":")
                if end == "":
                    if start == "":
                        vertices = vList[::]
                    else:
                        vertices = vList[int(start):]
                elif start == "":
                    vertices = vList[:int(end)]
                else:
                    vertices = vList[int(start):int(end)]
                verticesToChange.update({i for i in vertices})
            elif slice.count(":") == 2:
                vertices = []
                start, end, step = slice.split(":")
                if step == "":
                    step = "1"
                if end == "":
                    if start == "":
                        vertices = vList[::int(step)]
                    else:
                        vertices = vList[int(start)::int(step)]
                elif start == "":
                    vertices = vList[:int(end):int(step)]
                else:
                    vertices = vList[int(start):int(end):int(step)]
                verticesToChange.update({i for i in vertices})
        else:
            if int(slice) < 0:
                verticesToChange.add(int(slice) + vCount)
            else:
                verticesToChange.add(int(slice))
    return verticesToChange

def findIntExtEdges(verticesToChange, graph):
    internalEdges = set()
    externalEdges = set()
    for vertex in verticesToChange:
        vToRemove = set()
        nbrToRemove = set()
        for nbr, sym in nbrs[vertex]:
            if nbr in verticesToChange:
                internalEdges.add((vertex, nbr))
                internalEdges.add((nbr, vertex))
        for v1, v2 in graph['edges']:
            if vertex in {v1, v2}:
                if v1 in verticesToChange and v2 in verticesToChange:
                    internalEdges.add((v1, v2))
                    internalEdges.add((v2, v1))
                elif v1 in verticesToChange:
                    externalEdges.add((v1, v2))
                    vToRemove.add(v2)
                    nbrToRemove.add((v2, v1))
                elif v2 in verticesToChange:
                    externalEdges.add((v1, v2))
                    vToRemove.add(v1)
                    nbrToRemove.add((v1, v2))
        for v in vToRemove:
            if v in graph[vertex]['nbrs']:
                graph[vertex]['nbrs'].remove(v)
        for n, v in nbrToRemove:
            if vertex in graph[n]['nbrs']:
                graph[n]['nbrs'].remove(v)
    for vertex, nbr in externalEdges:
        if (vertex, nbr) in graph['edges']:
            graph['edges'].remove((vertex, nbr))
    return internalEdges, externalEdges, graph

def eDir(arg, graph):
    if arg[0] == "~":
        return edgeToggle(arg[1:], graph)
    if arg[0] not in {"!", "+", "*", "@"}:
        return edgeToggle(arg, graph)
    if arg[0] == "!":
        return edgeRemove(arg[1:], graph)
    if arg[0] == "+":
        return edgeAdd(arg[1:], graph)
    if arg[0] == "*":
        return edgeAddWProp(arg[1:], graph)
    if arg[0] == "@":
        return edgeAddProp(arg[1:], graph)
    return graph

def findEdgesDouble(arg, graph):
    typ = ""
    vertices = ["", ""]
    if "=" in arg:
        vertices = arg.split("=")
        typ = "="
    elif "~" in arg:
        vertices = arg.split("~")
        typ = "~"
    vscls1 = vsclsSplitEdge(vertices[0], len(graph['vertices']))
    vscls2 = vsclsSplitEdge(vertices[1], len(graph['vertices']))
    edgesToToggle = set()
    for idx, vertex in enumerate(vscls1):
        compVertex = vscls2[idx]
        edgesToToggle.add((vertex, compVertex))
        if typ == "=":
            edgesToToggle.add((compVertex, vertex))
    return edgesToToggle

def findEdgesDir(arg, graph):
    typ = arg[-1]
    arg = arg[:-1]
    dirs = []
    for i in range(len(arg) - 1, -1, -1):
        if arg[i] in {"N", "S", "E", "W"}:
            dirs.append(arg[i])
        else:
            break
    dirs = dirs[::-1]
    arg = arg[:len(arg) - len(dirs)]
    vertices = vsclsSplitEdge(arg, len(graph['vertices']))
    edgesToToggle = set()
    for vertex in vertices:
        for dire in dirs:
            if (vertex, dire) in nbrsSym:
                edgesToToggle.add((vertex, nbrsSym[(vertex, dire)]))
                if typ == "=":
                    edgesToToggle.add((nbrsSym[(vertex, dire)], vertex))
    return edgesToToggle

def edgeToggle(arg, graph):
    rwd = -1
    if "R" in arg:
        rwd = arg[arg.index("R")+1:]
        if rwd == "":
            rwd = graph['rwd']
        arg = arg[:arg.index("R")]
    if "N" in arg or "E" in arg or "W" in arg or "S" in arg:
        edgesToToggle = findEdgesDir(arg, graph)
    else:
        edgesToToggle = findEdgesDouble(arg, graph)
    for v1, v2 in edgesToToggle:
        if (v1, v2) in graph['edges']:
            graph['edges'].remove((v1, v2))
            graph[v1]['nbrs'].remove(v2)
        else:
            graph['edges'].add((v1, v2))
            graph[v1]['nbrs'].add(v2)
            if rwd != -1:
                graph['edgeProps'][(v1, v2)] = {'rwd': rwd}
    return graph       

def edgeRemove(arg, graph):
    rwd = -1
    if "R" in arg:
        arg = arg[:arg.index("R")]
    if "N" in arg or "E" in arg or "W" in arg or "S" in arg:
        edgesRemove = findEdgesDir(arg, graph)
    else:
        edgesRemove = findEdgesDouble(arg, graph)
    for v1, v2 in edgesRemove:
        if (v1, v2) in graph['edges']:
            graph['edges'].remove((v1, v2))
            graph[v1]['nbrs'].remove(v2)
    return graph

def edgeAdd(arg, graph):
    rwd = -1
    if "R" in arg:
        if arg.index("R") + 1 < len(arg):
            rwd = int(arg[arg.index("R") + 1:])
        else:
            rwd = graph['rwd']
        arg = arg[:arg.index("R")]
    if "N" in arg or "E" in arg or "W" in arg or "S" in arg:
        edgesToAdd = findEdgesDir(arg, graph)
    else:
        edgesToAdd = findEdgesDouble(arg, graph)
    for v1, v2 in edgesToAdd:
        if (v1, v2) not in graph['edges']:
            graph['edges'].add((v1, v2))
            graph[v1]['nbrs'].add(v2)
            if rwd != -1:
                graph['edgeProps'][(v1, v2)] = {'rwd': rwd}
    return graph
       
def edgeAddWProp(arg, graph):
    rwd = -1
    if "R" in arg:
        if arg.index("R") + 1 < len(arg):
            rwd = int(arg[arg.index("R") + 1:])
        else:
            rwd = graph['rwd']
        arg = arg[:arg.index("R")]
    if "N" in arg or "E" in arg or "W" in arg or "S" in arg:
        edgesToProp = findEdgesDir(arg, graph)
    else:
        edgesToProp = findEdgesDouble(arg, graph)
    argFirst = ""
    argSecond = ""
    for v1, v2 in edgesToProp:
        argFirst += str(v1) + ","
        argSecond += str(v2) + ","
    argToSend = argFirst[:-1] + "~" + argSecond[:-1]
    if argToSend != "~":
        graph = edgeAdd(argToSend, graph)
        for v1, v2 in edgesToProp:
            if rwd != -1:
                graph['edgeProps'][(v1, v2)] = {'rwd': rwd}
    return graph

def edgeAddProp(arg, graph):
    rwd = -1
    if "R" in arg:
        if arg.index("R") + 1 < len(arg):
            rwd = int(arg[arg.index("R") + 1:])
        else:
            rwd = graph['rwd']
        arg = arg[:arg.index("R")]
    if "N" in arg or "E" in arg or "W" in arg or "S" in arg:
        edgesToProp = findEdgesDir(arg, graph)
    else:
        edgesToProp = findEdgesDouble(arg, graph)
    if rwd != -1:
        for v1, v2 in edgesToProp:
            if (v1, v2) in graph['edges']:
                graph['edgeProps'][(v1, v2)] = {'rwd': rwd}
    return graph

def vsclsSplitEdge(stri, vCount):
    slices = stri.split(",")
    verticesToChange = []
    vList = [i for i in range(vCount)]
    for slice in slices:
        if ":" in slice:
            if slice.count(":") == 1:
                vertices = []
                start, end = slice.split(":")
                if end == "":
                    if start == "":
                        vertices = vList[::]
                    else:
                        vertices = vList[int(start):]
                elif start == "":
                    vertices = vList[:int(end)]
                else:
                    vertices = vList[int(start):int(end)]
                verticesToChange += vertices
            elif slice.count(":") == 2:
                vertices = []
                start, end, step = slice.split(":")
                if step == "":
                    step = "1"
                if end == "":
                    if start == "":
                        vertices = vList[::int(step)]
                    else:
                        vertices = vList[int(start)::int(step)]
                elif start == "":
                    vertices = vList[:int(end):int(step)]
                else:
                    vertices = vList[int(start):int(end):int(step)]
                verticesToChange += vertices
        else:
            if int(slice) < 0:
                verticesToChange.append(int(slice) + vCount)
            else:
                verticesToChange.append(int(slice))
    return verticesToChange

def removeExtra(graph):
    edgesToRemove = set()
    for edge in graph['edgeProps']:
        if edge not in graph['edges']:
            edgesToRemove.add(edge)
    for edge in edgesToRemove:
        del graph['edgeProps'][edge]
    return graph
    
def grfParse(lstArgs):
    global nbrs, nbrsSym
    graph = {}
    for arg in lstArgs:
        if arg[0] == "G":
            if arg[1] == "G":
                graph, nbrs, nbrsSym = graphDirG(arg[2:])
            elif arg[1] == "N":
                graph, nbrs, nbrsSym = graphDirN(arg[2:])
            else:
                graph, nbrs, nbrsSym = graphDirG(arg[1:])
        elif arg[0] == "V":
            graph = vDir(arg[1:], graph)
        elif arg[0] == "E":
            graph = eDir(arg[1:], graph)
        graph = removeExtra(graph)
    if graph['type'] == "G" and graph['width'] != 0:
        for vertex in graph['vertices']:
            edgeStr = ""
            for nbr, sym in nbrs[vertex]:
                if nbr in graph[vertex]['nbrs']:
                    edgeStr += sym
            graph[vertex]['sym'] = dirToSym[edgeStr]
    return graph
            
def grfSize(graph):
    return len(graph['vertices'])

def grfNbrs(graph, vertex):
    return graph[vertex]['nbrs']

def grfGProps(graph):
    if 'width' not in graph:
        return {'rwd': graph['rwd']}
    return {'rwd': graph['rwd'], 'width': graph['width']}

def grfVProps(graph, vertex):
    if vertex in graph['vertexProps']:
        return {'rwd': graph['vertexProps'][vertex]['rwd']}
    return {}

def grfEProps(graph, vertex1, vertex2):
    if (vertex1, vertex2) in graph['edgeProps']:
        return {'rwd': graph['edgeProps'][(vertex1, vertex2)]['rwd']}
    return {}

def display2D(str, width):
    splitUp = str.split("\n")
    return "\n".join([splitUp[0][i:i+width] for i in range(0, len(splitUp[0]), width)]) + ("\nJumps: " + splitUp[1] if splitUp[1] != "" else "")

def grfStrEdges(graph):
    if graph['type'] == "N":
        return ""
    if graph['width'] == 0:
        return ""
    finalStr = ""
    for vertex in graph:
        if isinstance(vertex, int):
            finalStr += str(graph[vertex]['sym'])
    jumpsStr = ""
    for v1, v2 in graph['edges']:
        v1Nbrs = {nbr for nbr, sym in nbrs[v1]}
        if v2 not in v1Nbrs:
            jumpsStr += f"{v1}~{v2};"
    if finalStr == "":
        return jumpsStr[:-1]
    return finalStr + "\n" + jumpsStr[:-1]

def grfStrProps(graph):
    finalStr = f"rwd: {graph['rwd']}" + (f", width: {graph['width']}" if 'width' in graph else "")
    vertexProps = ""
    if graph['vertexProps']:
        vertexProps = "\n" + "\n".join([f"{vertex}: rwd: {graph['vertexProps'][vertex]['rwd']}" for vertex in graph['vertexProps']])
    edgeProps = ""
    if graph['edgeProps']:
        edgeProps = "\n" + "\n".join([f"{edge}: rwd: {graph['edgeProps'][edge]['rwd']}" for edge in graph['edgeProps']])
    return finalStr + vertexProps + edgeProps
    
def grfValuePolicy(graph, policy, gamma):
    vals = [0 for i in range(len(graph['vertices']))]
    newVals = [graph['vertexProps'][i]['rwd'] if i in graph['vertexProps'] else 0 for i in range(len(graph['vertices']))]
    count = 0
    while max([abs(newVals[i] - vals[i]) for i in range(len(newVals))]) > 0.001 or count < len(graph['vertices']):
        vals = newVals.copy()
        for i in range(len(graph['vertices'])):
            if i in graph['vertexProps']:
                continue
            sumVal = 0
            lenVals = 0
            for nbr in policy[i]:
                if (i, nbr) in graph['edgeProps']:
                    sumVal += float(graph['edgeProps'][(i, nbr)]['rwd'])
                    lenVals += 1
                elif vals[nbr] != 0:
                    sumVal += vals[nbr]
                    lenVals += 1
            if lenVals > 0:
                newVals[i] = (sumVal / lenVals) * gamma if gamma > 1/2 else (sumVal / lenVals) - gamma
            else:
                newVals[i] = 0
        count += 1
    for i in range(len(newVals)):
        if newVals[i] == 0:
            newVals[i] = ''
    return newVals
    
def turnPolicy2D(graph, policy, width):
    if graph['type'] == "N" or graph['width'] == 0:
        finalStr = ""
        for i in range(len(policy)):
            if i in graph['vertexProps']:
                finalStr += "*"
            finalStr += "."
        return finalStr
    finalStr = ""
    jumpsStr = ""
    for i in range(len(policy)):
        if i in graph['vertexProps']:
            finalStr += "*"
            continue
        edgeStr = ""
        for nbr, sym in nbrs[i]:
            if nbr in policy[i]:
                edgeStr += sym
        finalStr += dirToSym[edgeStr]
    for i in range(len(policy)):
        for nbr in policy[i]:
            if nbr not in {n for n, sym in nbrs[i]}:
                jumpsStr += f"{i}~{nbr};"
    finalStr = "\n".join([finalStr[j : j + width] for j in range(0, len(finalStr), width)])
    return finalStr + ("\nJumps: " + jumpsStr[:-1] if jumpsStr != "" else "")

def grfPolicyFromValuation(graph, valuation):
    policy = []
    for i in graph['vertices']:
        if i in graph['vertexProps']:
            policy.append([])
            continue
        maxVal = -1
        maxNbrs = []
        for nbr in graph[i]['nbrs']:
            if (i, nbr) in graph['edgeProps']:
                val = float(graph['edgeProps'][(i, nbr)]['rwd'])
                if val > maxVal:
                    maxVal = val
                    maxNbrs = [nbr]
                elif val == maxVal:
                    maxNbrs.append(nbr)
                continue
            if valuation[nbr] == '':
                continue
            elif (valuation[nbr] - maxVal) > 0.00001 and valuation[nbr] > maxVal:
                maxVal = valuation[nbr]
                maxNbrs = [nbr]
            elif abs(valuation[nbr] - maxVal) < 0.00001:
                maxNbrs.append(nbr)
        policy.append(maxNbrs)
    return policy

def turnValuation2D(valuationOld, width):
    valuation = []
    for val in valuationOld:
        if val == '':
            valuation.append("    00")
        else:
            value = "%.2f" % val
            if float(value) == round(float(value)):
                strVal = str(round(float(value)))
                valuation.append(" " * (6 - len(strVal)) + strVal)
            else:
                valuation.append(" " * (6 - len(value)) + value)
    return "\n".join([" ".join([v for v in valuation[j : j + width]]) for j in range(0, len(valuation), width if width != 0 else len(valuation))])

def grfFindOptimalPolicy(graph):
    oldPolicy = [[nbr for nbr in graph[i]['nbrs']] for i in range(len(graph['vertices']))]
    newPolicy = grfPolicyFromValuation(graph, grfValuePolicy(graph, oldPolicy, 0.01))
    while newPolicy != oldPolicy:
        oldPolicy = newPolicy
        newPolicy = grfPolicyFromValuation(graph, grfValuePolicy(graph, oldPolicy, 0.01))
    return newPolicy

def main():
    graph = grfParse(args)
    strEdges = grfStrEdges(graph)
    print("Graph:")
    if strEdges != "":
        print(display2D(strEdges, graph['width']) if strEdges else "")
    print(grfStrProps(graph))
    optimalPolicy = grfFindOptimalPolicy(graph)
    print()
    print("Optimal policy:")
    print(turnPolicy2D(graph, optimalPolicy, graph['width'] if 'width' in graph else 1))
    print()
    print("Valuation:")
    print(turnValuation2D(grfValuePolicy(graph, optimalPolicy, 0.01), graph['width'] if 'width' in graph else grfSize(graph)))

setGlobals()
if __name__ == "__main__": main()

# Rohith Yelisetty, pd 3, 2025