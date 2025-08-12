import sys; args = sys.argv[1:]
import time
import math
start_time = time.time()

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

def print_sequence(step_list):
    if not step_list:
        for i in range(h):
            for j in range(w):
                print(start_puzzle[i * w + j], end=" ")
            print()
        return -1
    k = 7
    rows = len(step_list) // k + (len(step_list) % k != 0)
    for i in range(rows):
        for j in range(h):
            counter = len(step_list) % 7 if k * (i + 1) > len(step_list) else k
            for l in range(counter):
                for m in range(w):
                    print(step_list[i * k + l][j * w + m], end=" ")
                print(end="  ")
            print()
        print()
    return len(step_list) - 1

def get_height_width(length):
    sqrt_length = int(math.sqrt(length))
    for i in range(sqrt_length, 0, -1):
        if length % i == 0:
            height = i
            width = length // i
            return [height, width]
        
def count_inversions(puzzle):
    puzzle = puzzle.replace("_", "")
    count = 0
    for i in range(len(puzzle)):
        for j in range(i + 1, len(puzzle)):
            if puzzle[j] > puzzle[i]:
                count += 1
    return count % 2

def row(puzzle):
    return puzzle.index("_") // h + 1

def pathToStart(dct, goal, par):
    finalPath = [goal]
    parent = par
    while parent != start_puzzle:
        finalPath = [parent] + finalPath
        parent = dct[parent]
    return [start_puzzle] + finalPath

def getMovement(steps):
    pointer = steps[0].index("_")
    stepstring = ""
    for step in steps[1:]:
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

def BFS(start, goal):
    if start == goal:
        return [start]
    
    start_count = count_inversions(start)
    goal_count = count_inversions(goal)
    if w % 2 == 1 and start_count != goal_count:
        return None
    
    parseMe = [start]
    dctSeen = {start: ""}
    
    while parseMe:
        node = parseMe.pop(0)
        nbrs = neighbors(node)
        for nbr in nbrs:
            if nbr not in dctSeen:
                if nbr == goal:
                    return pathToStart(dctSeen, goal, node)
                parseMe.append(nbr)
                dctSeen[nbr] = node
    return None

goal_puzzle = "12345678_"
if len(args) > 1:
    goal_puzzle = args[1]

start_puzzle = args[0]
h, w = get_height_width(len(start_puzzle))
neighbor_list = neighbors_lookup(len(start_puzzle))
stepslist = BFS(start_puzzle, goal_puzzle)
steps = print_sequence(stepslist)
print("Steps: " + str(steps))
print("Time: " + "{:#.3g}".format(time.time() - start_time) + "s")
print("Space Movement: " + getMovement(stepslist))


# import random

# h, w = 3, 3

# def create_puzzle():
#     l = list("12345678_")
#     random.shuffle(l)
#     return "".join(l)

# solvables = []

# i = 0
# while len(solvables) < 1000:
#     start_time = time.time()
#     start_puzzle = create_puzzle()
#     neighbor_list = neighbors_lookup(len(start_puzzle))
#     path = BFS(start_puzzle, goal_puzzle)
#     if (path != None):
#         i += 1
#         solvables.append(len(path))
#         print(i)

# print(sum(solvables) / 1000)

# Rohith Yelisetty, pd 3, 2025