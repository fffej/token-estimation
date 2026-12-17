def solve(x):
    a = {}
    for w in x:
        a.setdefault(tuple(sorted(w.lower())), []).append(w)
    return list(a.values())
