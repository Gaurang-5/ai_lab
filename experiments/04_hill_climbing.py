"""Min-conflicts hill climbing with random restarts.
Seed 22 reproduces the notebook example; attempts include the first start.
"""
import random

def conflicts(rows):
    return sum(rows[a] == rows[b] or abs(rows[a]-rows[b]) == b-a
               for a in range(len(rows)) for b in range(a+1, len(rows)))

def solve(size=4, seed=22, attempts=100, budget=1000):
    if size < 1:
        raise ValueError("Board size must be positive.")
    rng = random.Random(seed)
    for attempt in range(1, attempts + 1):
        rows = [rng.randrange(size) for _ in range(size)]
        for step in range(budget + 1):
            if conflicts(rows) == 0:
                return rows, attempt, step
            if step == budget:
                break
            attacking = [c for c in range(size) if any(
                c != j and (rows[c] == rows[j] or
                abs(rows[c]-rows[j]) == abs(c-j)) for j in range(size))]
            column = rng.choice(attacking)
            scores = [conflicts(rows[:column]+[row]+rows[column+1:])
                      for row in range(size)]
            minimum = min(scores)
            rows[column] = rng.choice([row for row in range(size)
                                       if scores[row] == minimum])
    return None

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    print("N: 4")
    result = solve()
    if result:
        rows, attempts, steps = result
        print("Solution:", rows)
        print("Conflicting pairs:", conflicts(rows))
        print("Restarts:", attempts)
        print("Steps:", steps)
    else:
        print("No solution within the search budget.")
