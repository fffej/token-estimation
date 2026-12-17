def solve(x):
    a, b = x
    d = [[i + j for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i, c in enumerate(a, 1):
        for j, e in enumerate(b, 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (c != e))
            if min(i, j) >= 2 and a[i - 2 : i] == b[j - 2 : j][::-1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[-1][-1]
