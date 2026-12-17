from solution import solve


def test_case_1():
    assert solve({"z": ["a"], "b": ["c"]}) == ["a", "c", "b", "z"]


def test_case_2():
    assert solve({"a": ["b"], "b": ["a"]}) == None


def test_case_3():
    assert solve({"a": ["a"]}) == None


def test_case_4():
    assert solve({"c": ["a", "a"], "b": []}) == ["a", "b", "c"]
