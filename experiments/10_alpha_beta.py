"""Alpha-beta pruning on a nested game tree; root is MAX."""
def evaluate(tree, maximizing=True, alpha=float("-inf"),
             beta=float("inf"), stats=None):
    if stats is None:
        stats = {"leaves": 0, "cutoffs": 0}
    if isinstance(tree, (int, float)):
        stats["leaves"] += 1
        return tree
    if not tree:
        raise ValueError("An internal node needs at least one child.")
    best = float("-inf") if maximizing else float("inf")
    for index, child in enumerate(tree):
        score = evaluate(child, not maximizing, alpha, beta, stats)
        if maximizing:
            best, alpha = max(best, score), max(alpha, score)
        else:
            best, beta = min(best, score), min(beta, score)
        if alpha >= beta:
            if index < len(tree) - 1:
                stats["cutoffs"] += 1
            break
    return best

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    tree = [[[10, 9], [14, 16]], [[5, 4], [50, 3]]]
    stats = {"leaves": 0, "cutoffs": 0}
    print("Tree:", tree)
    print("Root value:", evaluate(tree, stats=stats))
    print("Visited leaves:", stats["leaves"], "of 8")
    print("Cutoffs:", stats["cutoffs"])
