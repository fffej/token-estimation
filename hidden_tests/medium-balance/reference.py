def solve(x):
    s = []
    for c in x:
        if c in "([{":
            s.append(c)
        if c in ")]}" and (not s or s.pop() != "([{"[")]}".index(c)]):
            return False
    return not s
