from solution import solve


def test_case_1():
    assert solve([2, 1, 2, 0, -1]) == [2, 1, 0, -1]


def test_case_2():
    assert solve([5, 5, 5]) == [5]


def test_case_3():
    assert solve([-2, 0]) == [-2, 0]


def test_case_4():
    assert solve([3]) == [3]
