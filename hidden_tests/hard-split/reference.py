def solve(x):
    s, words = x
    d = {0: []}
    for i in range(len(s)):
        if i in d:
            for w in words:
                if w and s.startswith(w, i):
                    j = i + len(w)
                    v = d[i] + [w]
                    if j not in d or (len(v), v) < (len(d[j]), d[j]):
                        d[j] = v
    return d.get(len(s))
