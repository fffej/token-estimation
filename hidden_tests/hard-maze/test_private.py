from solution import solve


def test_case_1():
    assert solve(["S#E"]) == 2


def test_case_2():
    assert solve(["S##E"]) == -1


def test_case_3():
    assert solve(["S##", ".#E"]) == 3


def test_case_4():
    assert solve(["S...", "###.", "E..."]) == 2
