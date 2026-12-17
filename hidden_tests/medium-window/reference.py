def solve(x):
    return [max(a[i : i + k]) for a, k in [x] if k > 0 for i in range(len(a) - k + 1)]
