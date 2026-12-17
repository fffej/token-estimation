from solution import solve


def test_case_1():
    assert solve("/a//b/../c/") == "/a/c"


def test_case_2():
    assert solve("/../../x") == "/x"


def test_case_3():
    assert solve("/a/./b") == "/a/b"


def test_case_4():
    assert solve("/...") == "/..."
