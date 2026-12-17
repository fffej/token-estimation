from solution import solve


def test_case_1():
    assert solve("Hello  WORLD") == True


def test_case_2():
    assert solve("abc") == True


def test_case_3():
    assert solve(" a a b ") == True


def test_case_4():
    assert solve("Été!") == True


def test_case_5():
    assert solve("([)]") == False


def test_case_6():
    assert solve("(([") == False


def test_case_7():
    assert solve("{x[y]}") == True


def test_case_8():
    assert solve("]") == False
