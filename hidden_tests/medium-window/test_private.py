from solution import solve


def test_case_1():
    assert solve(([1, 2, 3], 2)) == [2, 3]


def test_case_2():
    assert solve(([-2, -1, -3], 1)) == [-2, -1, -3]


def test_case_3():
    assert solve(([1], 0)) == []


def test_case_4():
    assert solve(([1], 2)) == []
