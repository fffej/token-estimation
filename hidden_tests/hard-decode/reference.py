def solve(x):
    s = n = ""
    stack = []
    for c in x:
        if c.isdecimal():
            n += c
        elif c == "[" and n and int(n) > 0:
            stack.append((s, int(n)))
            s = n = ""
        elif n:
            return None
        elif c == "]" and stack:
            a, k = stack.pop()
            s = a + s * k
        elif "a" <= c <= "z":
            s += c
        else:
            return None
    if not stack and not n:
        return s
