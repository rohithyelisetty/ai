import sys; args = sys.argv[1:]
import math

def get_height_width(length):
    sqrt_length = int(math.sqrt(length))
    for i in range(sqrt_length, 0, -1):
        if length % i == 0:
            height = i
            width = length // i
            return height, width

initialPzl = args[0]
args.pop(0)
if args:
    width = int(args[0])
    height = len(initialPzl) // width
else:
    height, width = get_height_width(len(initialPzl))
    
finalSet = set()

finalSet.add(initialPzl)
rotate1 = [initialPzl[offset + rs] for offset in range(0, width) for rs in range(len(initialPzl) - width, -1, -width)]
r1h, r1w = width, height
finalSet.add("".join(rotate1))
rotate2 = [rotate1[offset + rs] for offset in range(0, r1w) for rs in range(len(initialPzl) - r1w, -1, -r1w)]
r2h, r2w = height, width
finalSet.add("".join(rotate2))
rotate3 = [rotate2[offset + rs] for offset in range(0, r2w) for rs in range(len(initialPzl) - r2w, -1, -r2w)]
r3h, r3w = width, height
finalSet.add("".join(rotate3))

flip1 = [initialPzl[rs - offset] for rs in range(width - 1, len(initialPzl), width) for offset in range(0, width)]
finalSet.add("".join(flip1))
flip2 = [rotate1[rs - offset] for rs in range(r1w - 1, len(initialPzl), r1w) for offset in range(0, r1w)]
finalSet.add("".join(flip2))
flip3 = [rotate2[rs - offset] for rs in range(r2w - 1, len(initialPzl), r2w) for offset in range(0, r2w)]
finalSet.add("".join(flip3))
flip4 = [rotate3[rs - offset] for rs in range(r3w - 1, len(initialPzl), r3w) for offset in range(0, r3w)]
finalSet.add("".join(flip4))

for pzl in finalSet:
    print(pzl)

# Rohith Yelisetty, pd 3, 2025