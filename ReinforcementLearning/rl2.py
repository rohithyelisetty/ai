import sys; args = sys.argv[1:]


def monteCarlo(sz, actionReport):
    global size, strands, policy, edgeCt, edges, maxEdges
    if sz > 0:
        size = sz
        policy = [set() for v in range(sz)]
        edgeCt = 3 * size if size < 9 else 4 * size
        return []
    if len(actionReport) > 1 and actionReport[-1][1] > 0:
        policy[actionReport[-2][0]].add(actionReport[-1][0])
    if sz < 0: return []
    if sz == 0: return policy

# Rohith Yelisetty, pd 3, 2025