def solve(x):
    s = [{}]
    for op in x:
        c, *a = op.split()
        if c == "begin":
            s.append(s[-1].copy())
        elif c == "set":
            s[-1][a[0]] = a[1]
        elif c == "del":
            s[-1].pop(a[0], None)
        elif len(s) > 1:
            v = s.pop()
            if c == "commit":
                s[-1] = v
    return s[0]
