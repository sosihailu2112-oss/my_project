from calculator import add


def test_add_positive_numbers():
    assert add(10, 20) == 30



def test_add_negative_numbers():
    assert add(-5, -3) == -8


def test_add_zero():
    assert add(10, 0) == 10


def test_add_two_zeros():
    assert add(0, 0) == 0