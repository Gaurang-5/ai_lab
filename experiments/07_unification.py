"""First-order terms use tuples; variable names start with '?'."""
def variable(term):
    return isinstance(term, str) and term.startswith("?")

def substitute(term, bindings):
    if variable(term) and term in bindings:
        return substitute(bindings[term], bindings)
    if isinstance(term, tuple):
        return (term[0],) + tuple(substitute(t, bindings) for t in term[1:])
    return term

def occurs(name, term, bindings):
    term = substitute(term, bindings)
    return term == name or (isinstance(term, tuple) and
                            any(occurs(name, t, bindings) for t in term[1:]))

def unify(left, right, bindings=None):
    bindings = {} if bindings is None else dict(bindings)
    pending = [(left, right)]
    while pending:
        a, b = (substitute(t, bindings) for t in pending.pop())
        if a == b:
            continue
        if variable(b) and not variable(a):
            a, b = b, a
        if variable(a):
            if occurs(a, b, bindings):
                return None
            bindings[a] = b
        elif isinstance(a, tuple) and isinstance(b, tuple):
            if len(a) != len(b) or a[0] != b[0]:
                return None
            pending.extend(zip(a[1:], b[1:]))
        else:
            return None
    return {key: substitute(value, bindings) for key, value in bindings.items()}

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    left = ("P", "?x", ("f", "?z"))
    right = ("P", "b", "?y")
    print("First expression: ('P', 'x', ('f', 'z'))")
    print("Second expression: ('P', 'b', 'y')")
    answer = unify(left, right)
    if answer is not None:
        print("Unification successful")
        print("MGU:")
        for name in sorted(answer):
            value = str(answer[name]).replace("?", "")
            print(name[1:], "=", value)
    else:
        print("Unification failed")
