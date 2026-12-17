from solution import solve


def test_case_1():
    assert solve([2, 1, 2, 0, -1]) == [(-1, 2)]


def test_case_2():
    assert solve([5, 5, 5]) == [(5, 5)]


def test_case_3():
    assert solve([-2, 0]) == [(-2, -2), (0, 0)]


def test_case_4():
    assert solve([3]) == [(3, 3)]


def test_case_5():
    assert solve([8, 2, 3, 5, 6]) == [(2, 3), (5, 6), (8, 8)]
