"""Forward chaining over function-free, range-restricted Horn rules."""
from importlib import import_module
logic = import_module("07_unification")

FACTS = {("American", "Robert"), ("Missile", "T1"),
         ("Owns", "A", "T1"), ("Enemy", "A", "America")}
RULES = [
    ([("Missile", "?x")], ("Weapon", "?x")),
    ([("Missile", "?x"), ("Owns", "A", "?x")],
     ("Sells", "Robert", "?x", "A")),
    ([("Enemy", "?x", "America")], ("Hostile", "?x")),
    ([("American", "?p"), ("Weapon", "?w"),
      ("Sells", "?p", "?w", "?n"), ("Hostile", "?n")],
     ("Criminal", "?p")),
]

def infer(facts, rules):
    known, trace = set(facts), []
    while True:
        additions = set()
        for premises, conclusion in rules:
            matches = [{}]
            for premise in premises:
                following = []
                for bindings in matches:
                    for fact in sorted(known):
                        result = logic.unify(premise, fact, bindings)
                        if result is not None:
                            following.append(result)
                matches = following
            additions.update(logic.substitute(conclusion, b) for b in matches)
        additions -= known
        if not additions:
            return known, trace
        trace.append(sorted(additions))
        known.update(additions)

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    print("Initial facts:", sorted(FACTS))
    closure, trace = infer(FACTS, RULES)
    for round_no, derived in enumerate(trace, 1):
        print("Round", round_no, derived)
    print("Criminal(Robert) proved:", ("Criminal", "Robert") in closure)
