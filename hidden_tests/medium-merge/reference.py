def solve(x):
    a = []
    for l, r in sorted(x):
        if a and l <= a[-1][1]:
            a[-1] = (a[-1][0], max(r, a[-1][1]))
        else:
            a.append((l, r))
    return a
