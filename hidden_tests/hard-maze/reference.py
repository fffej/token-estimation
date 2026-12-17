def solve(x):
    q = [(i, r.index("S"), 0, 0) for i, r in enumerate(x) if "S" in r]
    seen = set()
    for i, j, b, n in q:
        if not (0 <= i < len(x) and 0 <= j < len(x[0])):
            continue
        b += x[i][j] == "#"
        if b > 1 or (i, j, b) in seen:
            continue
        seen.add((i, j, b))
        if x[i][j] == "E":
            return n
        for u, v in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            q.append((i + u, j + v, b, n + 1))
    return -1
