def solve(x):
    a = []
    for n in sorted(set(x)):
        if a and a[-1][1] == n - 1:
            a[-1] = (a[-1][0], n)
        else:
            a.append((n, n))
    return a
