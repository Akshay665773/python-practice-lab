import pytest

from calculator import calculate, evaluate


@pytest.mark.parametrize("a,op,b,expected", [
    (2, "+", 3, 5),
    (5, "-", 7, -2),
    (4, "*", 2.5, 10),
    (9, "/", 3, 3),
])
def test_calculate(a, op, b, expected):
    assert calculate(a, op, b) == expected


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        calculate(1, "/", 0)


def test_unknown_operator_raises():
    with pytest.raises(ValueError):
        calculate(1, "^", 2)


def test_evaluate_parses_spaces_and_decimals():
    assert evaluate(" 7.5 / 2.5 ") == 3
    assert evaluate("-2 + 5") == 3


def test_evaluate_rejects_garbage():
    with pytest.raises(ValueError):
        evaluate("two plus three")
