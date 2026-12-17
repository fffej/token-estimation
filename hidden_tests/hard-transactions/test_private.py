from solution import solve


def test_case_1():
    assert solve(["set a b", "begin", "set a c", "commit"]) == {"a": "c"}


def test_case_2():
    assert solve(["begin", "begin", "set x y", "commit", "rollback"]) == {}


def test_case_3():
    assert solve(["set a b", "begin", "del a"]) == {"a": "b"}


def test_case_4():
    assert solve(["rollback", "set x y", "del z", "commit"]) == {"x": "y"}


def test_case_5():
    assert solve(["set a b", "begin", "del a", "commit"]) == {}
