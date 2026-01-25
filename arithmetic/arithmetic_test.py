# simple calculator's unit tests

import pytest 
from arithmetic import add, minus, multiply

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
    (1.5, 2.5, 4.0),
    (10**18, 1, 10**18 + 1),
])
def test_add_numeric_cases(a, b, expected):
    assert add(a, b) == expected


def test_add_properties_and_errors():
    # identity
    assert add(5, 0) == 5
    # commutativity
    assert add(3, 4) == add(4, 3)
    # associativity
    assert add(add(1, 2), 3) == add(1, add(2, 3))
    # errors for non-numeric inputs
    with pytest.raises(ValueError, match="Error NaN"):
        add(2, 'a')
    with pytest.raises(ValueError, match="Error NaN"):
        add(None, 3)
    with pytest.raises(ValueError, match="Error NaN"):
        add("123", "456")


def test_add_decimal_places_limited():
    # results should not have more than 2 decimal places
    cases = [
        (1.005, 0.005, 1.01),
        (1.234, 0.001, 1.24),
        (0.1, 0.2, 0.3),
        (2.3456, 0.0044, 2.35),
    ]
    for a, b, expected in cases:
        result = add(a, b)
        assert result == expected


@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),
    (0, 0, 0),
    (-1, -1, 0),
    (10, 5, 5),
    (1.5, 0.5, 1.0),
])
def test_minus_numeric_cases(a, b, expected):
    assert minus(a, b) == expected


def test_minus_properties_and_errors():
    # subtracting zero
    assert minus(5, 0) == 5
    # subtracting itself yields zero
    assert minus(4, 4) == 0
    # relationship: a - b == -(b - a)
    assert minus(3, 1) == -(minus(1, 3))
    # errors for non-numeric inputs
    with pytest.raises(ValueError, match="Error NaN"):
        minus(-1, 'a')
    with pytest.raises(ValueError, match="Error NaN"):
        minus(1, 'text')
    with pytest.raises(ValueError, match="Error NaN"):
        minus(None, 1)


def test_minus_decimal_places_limited():
    cases = [
        (1.005, 0.005, 1.00),
        (1.234, 0.001, 1.23),
        (2.3456, 0.0044, 2.34),
        (0.3, 0.1, 0.2),
    ]
    for a, b, expected in cases:
        result = minus(a, b)
        assert result == expected


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6),
    (-1, 1, -1),
    (0, 10, 0),
    (1.5, 2, 3.0),
    (10**6, 10**6, 10**12),
])
def test_multiply_numeric_cases(a, b, expected):
    assert multiply(a, b) == expected


def test_multiply_properties_and_errors():
    # identity
    assert multiply(5, 1) == 5
    # zero property
    assert multiply(5, 0) == 0
    # commutativity
    assert multiply(3, 4) == multiply(4, 3)
    # associativity
    assert multiply(multiply(2, 3), 4) == multiply(2, multiply(3, 4))
    # errors for non-numeric inputs
    with pytest.raises(ValueError, match="Error NaN"):
        multiply(2, 'a')
    with pytest.raises(ValueError, match="Error NaN"):
        multiply(3, 'text')
    with pytest.raises(ValueError, match="Error NaN"):
        multiply(None, 2)
    # additional numeric case
    assert multiply(10, 1.5) == 15


def test_multiply_decimal_places_limited():
    cases = [
        (1.005, 0.005, 0.01),
        (1.234, 0.001, 0.0),
        (2.3456, 0.0044, 0.01),
        (0.1, 0.2, 0.02),
    ]
    for a, b, expected in cases:
        result = multiply(a, b)
        assert result == expected
