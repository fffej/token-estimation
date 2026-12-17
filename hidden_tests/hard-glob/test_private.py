from solution import solve


def test_case_1():
    assert solve(("a", "")) == False


def test_case_2():
    assert solve(("", "**")) == True


def test_case_3():
    assert solve(("abc", "a*?")) == True


def test_case_4():
    assert solve(("abc", "a*d")) == False


def test_case_5():
    assert solve(("ab", "[ab]")) == False


def test_case_6():
    assert solve(("aaaab", "*a*a?b")) == True
