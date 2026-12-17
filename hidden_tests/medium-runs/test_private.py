from solution import solve


def test_case_1():
    assert solve("Hello  WORLD") == [
        ("H", 1),
        ("e", 1),
        ("l", 2),
        ("o", 1),
        (" ", 2),
        ("W", 1),
        ("O", 1),
        ("R", 1),
        ("L", 1),
        ("D", 1),
    ]


def test_case_2():
    assert solve("abc") == [("a", 1), ("b", 1), ("c", 1)]


def test_case_3():
    assert solve(" a a b ") == [
        (" ", 1),
        ("a", 1),
        (" ", 1),
        ("a", 1),
        (" ", 1),
        ("b", 1),
        (" ", 1),
    ]


def test_case_4():
    assert solve("Été!") == [("É", 1), ("t", 1), ("é", 1), ("!", 1)]


def test_case_5():
    assert solve("aaabbbaa") == [("a", 3), ("b", 3), ("a", 2)]
