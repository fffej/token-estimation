from solution import solve


def test_case_1():
    assert solve("2[a3[b]]c") == "abbbabbbc"


def test_case_2():
    assert solve("12[z]") == "zzzzzzzzzzzz"


def test_case_3():
    assert solve("a2[]") == "a"


def test_case_4():
    assert solve("2[a") == None


def test_case_5():
    assert solve("3") == None


def test_case_6():
    assert solve("a]") == None


def test_case_7():
    assert solve("[b]") == None


def test_case_8():
    assert solve("0[x]") == None
