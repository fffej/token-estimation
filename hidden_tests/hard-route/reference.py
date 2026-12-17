def solve(x):
    import heapq

    edges, start, end = x
    q = [(0, [start])]
    seen = set()
    while q:
        d, p = heapq.heappop(q)
        u = p[-1]
        if u == end:
            return p
        if u in seen:
            continue
        seen.add(u)
        for a, b, w in edges:
            if a == u:
                heapq.heappush(q, (d + w, p + [b]))
