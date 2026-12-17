from solution import solve


def test_case_1():
    assert solve(4) == "IV"


def test_case_2():
    assert solve(9) == "IX"


def test_case_3():
    assert solve(49) == "XLIX"


def test_case_4():
    assert solve(944) == "CMXLIV"


def test_case_5():
    assert solve(1994) == "MCMXCIV"


def test_case_6():
    assert solve(3999) == "MMMCMXCIX"
