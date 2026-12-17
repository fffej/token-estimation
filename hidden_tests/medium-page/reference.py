def solve(x):
    a, p, s = x
    if min(p, s) > 0:
        return a[(p - 1) * s : p * s], len(a) > p * s
