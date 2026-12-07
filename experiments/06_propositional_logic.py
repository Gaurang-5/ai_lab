"""Truth-table entailment for the notebook's knowledge base."""
from itertools import product

def knowledge_base(model):
    p, q, r = (model[symbol] for symbol in "PQR")
    return ((not q) or p) and ((not p) or (not q)) and (q or r)

def entails(query):
    counterexamples = []
    for values in product((False, True), repeat=3):
        model = dict(zip("PQR", values))
        if knowledge_base(model) and not query(model):
            counterexamples.append(model)
    return not counterexamples, counterexamples

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    print("KB = (Q -> P) AND (P -> NOT Q) AND (Q OR R)")
    queries = {
        "R": lambda m: m["R"],
        "R -> P": lambda m: not m["R"] or m["P"],
        "Q -> R": lambda m: not m["Q"] or m["R"],
    }
    for label, query in queries.items():
        valid, examples = entails(query)
        print(label, "entailed:", valid)
        for example in examples:
            print("Counterexample:", example)
