def solve(x):
    n, req = x
    d = {}
    m = 0
    for k in req:
        m += k not in d
        d.pop(k, None)
        d[k] = 1
        if len(d) > n:
            del d[next(iter(d))]
    return m, list(d)
