def solve(x):
    a = []
    for c in x.split("/"):
        if c == "..":
            a = a[:-1]
        elif c not in ("", "."):
            a.append(c)
    return "/" + "/".join(a)
