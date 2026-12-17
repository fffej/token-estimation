def solve(x):
    out = {}
    for k, v in x.items():
        if isinstance(v, dict):
            out.update({k + "." + p: n for p, n in solve(v).items()})
        else:
            out[k] = v
    return out
