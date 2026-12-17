from solution import solve


def test_case_1():
    assert solve([(3, 5), (1, 3)]) == [(1, 5)]


def test_case_2():
    assert solve([(0, 9), (1, 2), (10, 11)]) == [(0, 9), (10, 11)]


def test_case_3():
    assert solve([(1, 1), (1, 1)]) == [(1, 1)]
