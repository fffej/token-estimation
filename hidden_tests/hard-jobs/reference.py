def solve(x):
    d = {}
    for a, b, w in sorted(x, key=lambda t: t[1]):
        d[b] = max(d.get(b, 0), w + max([0] + [v for k, v in d.items() if k <= a]))
    return max(d.values(), default=0)
