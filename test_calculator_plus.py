from calculator_plus import Calculator


def test_basic_operations():
    calc = Calculator()
    assert calc.add(10, 5) == 15
    assert calc.subtract(10, 5) == 5
    assert calc.multiply(10, 5) == 50
    assert calc.divide(10, 5) == 2


def test_square_root():
    calc = Calculator()
    assert calc.square_root(25) == 5


def test_divide_by_zero_raises_error():
    calc = Calculator()
    try:
        calc.divide(10, 0)
    except ValueError as exc:
        assert str(exc) == "Cannot divide by zero."
    else:
        raise AssertionError("Expected ValueError for divide by zero")


def test_negative_square_root_raises_error():
    calc = Calculator()
    try:
        calc.square_root(-4)
    except ValueError as exc:
        assert str(exc) == "Cannot calculate square root of a negative number."
    else:
        raise AssertionError("Expected ValueError for negative square root")
