"""Graph DFS for the 8-puzzle; zero denotes the blank."""
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 4, 0, 5, 7, 8, 6)

def successors(state):
    blank = state.index(0)
    row, column = divmod(blank, 3)
    for label, dr, dc in (("Right",0,1),("Down",1,0),
                          ("Left",0,-1),("Up",-1,0)):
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

def search(start, goal=GOAL, stats=None):
    stats = {} if stats is None else stats
    stats["explored"] = 0
    frontier = [(start, [("Start", start)])]
    visited = set()
    while frontier:
        state, path = frontier.pop()
        if state in visited:
            continue
        visited.add(state)
        stats["explored"] += 1
        if state == goal:
            return path
        for move, child in reversed(list(successors(state))):
            if child not in visited:
                frontier.append((child, path + [(move, child)]))
    return None

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    stats = {}
    path = search(START, stats=stats)
    print("Total nodes explored:", stats["explored"])
    print("Total moves:", len(path)-1)
    show(path)
