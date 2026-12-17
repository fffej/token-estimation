def solve(x):
    return sorted((n for n in x if n % 2 == 0), reverse=True)
