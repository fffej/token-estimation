from solution import solve


def test_case_1():
    assert solve(("abc", ["a", "ab", "bc", "c"])) == ["a", "bc"]


def test_case_2():
    assert solve(("ab", ["", "a"])) == None


def test_case_3():
    assert solve(("aaaa", ["a", "aa", "aaa"])) == ["a", "aaa"]


def test_case_4():
    assert solve(("cats", ["cats", "cat", "s"])) == ["cats"]
