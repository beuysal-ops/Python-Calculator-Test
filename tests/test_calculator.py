from calculator import add, multiply, subtract


def test_subtract_positive_integers():
    assert subtract(9, 4) == 5


def test_add_negative_integer():
    assert add(7, -2) == 5


def test_multiply_two_negatives():
    assert multiply(-3, -4) == 12
