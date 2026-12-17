def solve(x):
    from itertools import groupby

    return [(c, len(list(g))) for c, g in groupby(x)]
