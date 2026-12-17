from solution import solve


def test_case_1():
    assert solve(["Eat", "tea", "cat", "ATE"]) == [["Eat", "tea", "ATE"], ["cat"]]


def test_case_2():
    assert solve(["", "", "b"]) == [["", ""], ["b"]]


def test_case_3():
    assert solve(["a", "A", "ab", "ba"]) == [["a", "A"], ["ab", "ba"]]
