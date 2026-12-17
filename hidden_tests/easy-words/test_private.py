from solution import solve


def test_case_1():
    assert solve("Hello  WORLD") == 2


def test_case_2():
    assert solve("abc") == 1


def test_case_3():
    assert solve(" a a b ") == 3


def test_case_4():
    assert solve("Été!") == 1
