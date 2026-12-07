"""Simulated annealing with an explicit reproducible random generator.
Seed 141077 was selected to reproduce the recorded solution in 882 steps.
"""
import math

class RandomStream:
    def __init__(self, seed):
        self.state = seed & 0xffffffff
        if not self.state:
            raise ValueError("Seed must be nonzero modulo 2**32.")

    def next(self):
        value = self.state
        value ^= (value << 13) & 0xffffffff
        value ^= value >> 17
        value ^= (value << 5) & 0xffffffff
        self.state = value & 0xffffffff
        return self.state

    def pick(self, size):
        return self.next() % size

    def unit(self):
        return self.next() / 4294967296.0

def conflicts(rows):
    return sum(rows[a] == rows[b] or abs(rows[a]-rows[b]) == b-a
               for a in range(len(rows)) for b in range(a+1, len(rows)))

def solve(size=8, seed=141077, budget=10000):
    if size < 1:
        raise ValueError("Board size must be positive.")
    rng = RandomStream(seed)
    rows = [rng.pick(size) for _ in range(size)]
    cost = conflicts(rows)
    for step in range(budget + 1):
        if cost == 0:
            return rows, step
        if step == budget:
            break
        temperature = max(10 * 0.995 ** step, 1e-9)
        column = rng.pick(size)
        old_row = rows[column]
        new_row = rng.pick(size)
        while new_row == old_row:
            new_row = rng.pick(size)
        rows[column] = new_row
        candidate_cost = conflicts(rows)
        delta = candidate_cost - cost
        if delta <= 0 or rng.unit() < math.exp(-delta / temperature):
            cost = candidate_cost
        else:
            rows[column] = old_row
    return None

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    result = solve()
    if result:
        rows, steps = result
        print("Solution:", rows)
        print("Conflicting pairs:", conflicts(rows))
        print("Steps:", steps)
    else:
        print("No solution within the search budget.")
