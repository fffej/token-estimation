from solution import solve


def test_case_1():
    assert solve(([1, 2, 3], 1, 2)) == ([1, 2], True)


def test_case_2():
    assert solve(([1, 2, 3], 2, 2)) == ([3], False)


def test_case_3():
    assert solve(([1], 3, 1)) == ([], False)


def test_case_4():
    assert solve(([], 0, 2)) == None


def test_case_5():
    assert solve(([], 2, 0)) == None
