import pytest

from agent.calculator import CalculatorError, calculate


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2+3*4", "14"),
        ("۱۵٪ * ۲۴۰۰۰۰", "36000"),
        ("240,000 / 3", "80000"),
        ("۲٫۵ × ۴", "10"),
        ("sqrt(16) + 2^3", "12"),
        ("0.1+0.2", "0.3"),
        ("(120000/3)*5", "200000"),
    ],
)
def test_calculates(expression, expected):
    assert calculate(expression) == expected


@pytest.mark.parametrize(
    "expression",
    ["1/0", "9**9**9", "__import__('os')", "2+", "sqrt(-1)", "(-8)**(1/3)", "abc", "10 % 3"],
)
def test_rejects_bad_input(expression):
    with pytest.raises(CalculatorError):
        calculate(expression)