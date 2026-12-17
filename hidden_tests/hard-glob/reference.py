def solve(x):
    from functools import cache

    @cache
    def f(s, p):
        if not p:
            return not s
        if p[0] == "*":
            return f(s, p[1:]) or bool(s) and f(s[1:], p)
        return bool(s) and p[0] in ("?", s[0]) and f(s[1:], p[1:])

    return f(*x)
