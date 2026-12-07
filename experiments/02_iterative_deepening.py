"""Iterative deepening with path-local cycle detection."""
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 4, 0, 5, 7, 8, 6)

def successors(state):
    blank = state.index(0)
    row, column = divmod(blank, 3)
    for label, dr, dc in (("Down",1,0),("Left",0,-1),
                          ("Up",-1,0),("Right",0,1)):
        nr, nc = row + dr, column + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            other = nr * 3 + nc
            child = list(state)
            child[blank], child[other] = child[other], child[blank]
            yield label, tuple(child)

def show(path):
    if path is None:
        print("No solution within the search limit.")
        return
    print("Moves:", [move for move, _ in path[1:]])
    for step, (move, state) in enumerate(path):
        print(f"Step {step}: {move}")
        for row in range(0, 9, 3):
            print(*state[row:row+3])

def limited(state, goal, depth, path, ancestors, stats):
    stats["explored"] += 1
    if state == goal:
        return path
    if depth == 0:
        return None
    for move, child in successors(state):
        if child not in ancestors:
            found = limited(child, goal, depth - 1,
                            path + [(move, child)], ancestors | {child}, stats)
            if found is not None:
                return found
    return None

def search(start, goal=GOAL, max_depth=20, stats=None):
    stats = {} if stats is None else stats
    stats["explored"] = 0
    for depth in range(max_depth + 1):
        found = limited(start, goal, depth, [("Start", start)], {start}, stats)
        if found is not None:
            return found
    return None

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    stats = {}
    path = search(START, stats=stats)
    print("Total nodes:", stats["explored"])
    print("Depth:", len(path)-1)
    print("Total moves:", len(path)-1)
    show(path)
