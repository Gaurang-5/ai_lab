"""FOL refutation by finite grounding and propositional resolution.
Complete for this function-free finite-domain example, not arbitrary FOL.
"""
from itertools import product

# Each literal is (positive, predicate, arguments...).
CLAUSES = [
    ((False, "Food", "?x"), (True, "Likes", "John", "?x")),
    ((True, "Food", "Apple"),),
    ((True, "Food", "Vegetables"),),
    ((False, "Eats", "?y", "?z"), (True, "Killed", "?y"),
     (True, "Food", "?z")),
    ((True, "Eats", "Anil", "Peanuts"),),
    ((True, "Alive", "Anil"),),
    ((False, "Eats", "Anil", "?w"), (True, "Eats", "Harry", "?w")),
    ((True, "Killed", "?x"), (True, "Alive", "?x")),
    ((False, "Alive", "?x"), (False, "Killed", "?x")),
]

def ground(clauses):
    constants = sorted({arg for clause in clauses for lit in clause
                        for arg in lit[2:] if not arg.startswith("?")})
    grounded = set()
    for clause in clauses:
        names = sorted({a for lit in clause for a in lit[2:]
                        if a.startswith("?")})
        for values in product(constants, repeat=len(names)):
            binding = dict(zip(names, values))
            grounded.add(frozenset((lit[0], lit[1]) +
                tuple(binding.get(a, a) for a in lit[2:]) for lit in clause))
    return grounded

def opposite(literal):
    return (not literal[0],) + literal[1:]

def refute(clauses, negated_query):
    known = ground(clauses + [(negated_query,)])
    support = [frozenset((negated_query,))]
    trace = []
    while support:
        left = support.pop(0)
        for right in sorted(known, key=lambda c: (len(c), sorted(c))):
            for literal in sorted(left):
                complement = opposite(literal)
                if complement not in right:
                    continue
                result = (left - {literal}) | (right - {complement})
                if any(opposite(item) in result for item in result):
                    continue
                if result not in known:
                    trace.append((left, right, result))
                    if not result:
                        return True, trace
                    known.add(result)
                    support.append(result)
    return False, trace

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    success, trace = refute(CLAUSES, (False, "Likes", "John", "Peanuts"))
    for number, (_, _, clause) in enumerate(trace, 1):
        print("Resolvent", number, sorted(clause) if clause else "EMPTY")
    print("Likes(John, Peanuts) proved:", success)
