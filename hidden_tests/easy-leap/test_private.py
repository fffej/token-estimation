from solution import solve


def test_case_1():
    assert solve(2000) == True


def test_case_2():
    assert solve(2024) == True


def test_case_3():
    assert solve(2023) == False


def test_case_4():
    assert solve(2100) == False
