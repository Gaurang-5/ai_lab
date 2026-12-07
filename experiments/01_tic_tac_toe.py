"""Tic-tac-toe: human X versus minimax O. Use --demo for a replay."""
import sys

LINES = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),
         (1,4,7),(2,5,8),(0,4,8),(2,4,6))

def outcome(cells):
    for a, b, c in LINES:
        if cells[a] != "." and cells[a] == cells[b] == cells[c]:
            return cells[a]
    return "draw" if "." not in cells else None

def minimax(cells, token):
    result = outcome(cells)
    if result:
        return {"O": 1, "X": -1, "draw": 0}[result]
    scores = []
    for position, value in enumerate(cells):
        if value == ".":
            child = cells[:position] + token + cells[position+1:]
            scores.append(minimax(child, "X" if token == "O" else "O"))
    return (max if token == "O" else min)(scores)

def choose_move(cells):
    available = [i for i, value in enumerate(cells) if value == "."]
    return max(available, key=lambda i: minimax(
        cells[:i] + "O" + cells[i+1:], "X"))

def play(demo=False):
    cells, token, moves = "." * 9, "X", 0
    while not outcome(cells):
        if token == "O":
            position = choose_move(cells)
        elif demo:
            position = cells.index(".")
        else:
            try:
                position = int(input("Choose a cell (1-9): ")) - 1
                if not 0 <= position < 9 or cells[position] != ".":
                    raise ValueError
            except ValueError:
                print("Enter an unused cell from 1 to 9.")
                continue
        cells = cells[:position] + token + cells[position+1:]
        moves += 1
        print(f"{token} plays cell {position + 1}")
        for row in range(0, 9, 3):
            print(" ".join(cells[row:row+3]))
        token = "O" if token == "X" else "X"
    print("Result:", outcome(cells), "| Moves:", moves)

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    play("--demo" in sys.argv)
