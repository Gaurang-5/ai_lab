"""A* search with the misplaced-tile heuristic."""
import heapq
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

def heuristic(state, goal):
    return sum(tile != 0 and tile != target
               for tile, target in zip(state, goal))

def search(start, goal=GOAL):
    queue = [(heuristic(start, goal), 0, start)]
    distance, parent = {start: 0}, {start: None}
    while queue:
        _, cost, state = heapq.heappop(queue)
        if cost != distance[state]:
            continue
        if state == goal:
            path = []
            while parent[state] is not None:
                previous, move = parent[state]
                path.append((move, state))
                state = previous
            return [("Start", start)] + path[::-1]
        for move, child in successors(state):
            candidate = cost + 1
            if candidate < distance.get(child, float("inf")):
                distance[child] = candidate
                parent[child] = (state, move)
                priority = candidate + heuristic(child, goal)
                heapq.heappush(queue, (priority, candidate, child))
    return None

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    path = search((1, 2, 3, 0, 4, 6, 7, 5, 8))
    print("Solution found in", len(path)-1, "moves")
    show(path)
    for step, (_, state) in enumerate(path):
        h = heuristic(state, GOAL)
        print(f"Step {step}: g={step}, h={h}, f={step+h}")
