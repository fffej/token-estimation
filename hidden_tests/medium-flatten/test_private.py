from solution import solve


def test_case_1():
    assert solve({"a": {"b": 2}}) == {"a.b": 2}


def test_case_2():
    assert solve({"a": {}, "b": [1]}) == {"b": [1]}


def test_case_3():
    assert solve({"x": {"y": {"z": 1}}, "w": None}) == {"x.y.z": 1, "w": None}
