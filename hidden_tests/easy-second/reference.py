def solve(x):
    return sorted(set(x))[-2] if len(set(x)) > 1 else None
