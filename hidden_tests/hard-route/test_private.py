from solution import solve


def test_case_1():
    assert solve(([], "a", "b")) == None


def test_case_2():
    assert solve(([("a", "b", 3), ("a", "c", 1), ("c", "b", 1)], "a", "b")) == [
        "a",
        "c",
        "b",
    ]


def test_case_3():
    assert solve(
        (
            [
                ("a", "b", 2),
                ("a", "b", 1),
                ("b", "a", 1),
                ("a", "c", 1),
                ("c", "d", 1),
                ("b", "d", 1),
            ],
            "a",
            "d",
        )
    ) == ["a", "b", "d"]
