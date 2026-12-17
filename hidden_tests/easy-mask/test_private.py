from solution import solve


def test_case_1():
    assert solve("Hello  WORLD") == "********ORLD"


def test_case_2():
    assert solve("abc") == "abc"


def test_case_3():
    assert solve(" a a b ") == "***a b "


def test_case_4():
    assert solve("Été!") == "Été!"
