from cicd.base import add


def test_add_basic():
    assert add(1, 2) == 3


def test_add_zero():
    assert add(0, 5) == 5
    assert add(5, 0) == 5


def test_add_negative():
    assert add(-1, 2) == 1
    assert add(3, -2) == 1


