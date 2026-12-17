from solution import solve


def test_case_1():
    assert solve(-1) == 0


def test_case_2():
    assert solve(99) == 99


def test_case_3():
    assert solve(101) == 100


def test_case_4():
    assert solve(100) == 100


def test_case_5():
    assert solve(1) == 1
