from solution import solve


def test_case_1():
    assert solve([(1, 3, 8), (1, 2, 5), (2, 3, 6)]) == 11


def test_case_2():
    assert solve([(0, 1, -1)]) == 0


def test_case_3():
    assert solve([(1, 4, 8), (2, 3, 6), (3, 5, 1)]) == 8


def test_case_4():
    assert solve([(0, 1, 2), (0, 1, 3)]) == 3
