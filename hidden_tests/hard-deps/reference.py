def solve(x):
    d = {k: set(v) for k, v in x.items()}
    left = set(d).union(*d.values())
    out = []
    while left:
        ready = [k for k in left if not d.get(k, set()) & left]
        if not ready:
            return None
        k = min(ready)
        out.append(k)
        left.remove(k)
    return out
