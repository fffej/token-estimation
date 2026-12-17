from solution import solve


def test_case_1():
    assert solve(("ab", "ba")) == 1


def test_case_2():
    assert solve(("ca", "abc")) == 3


def test_case_3():
    assert solve(("kitten", "sitting")) == 3


def test_case_4():
    assert solve(("", "abc")) == 3


def test_case_5():
    assert solve(("abcd", "badc")) == 2
