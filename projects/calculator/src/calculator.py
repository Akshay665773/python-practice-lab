"""Pure calculator logic. No input()/print() here, so it is easy to test."""
import re

OPERATORS = {"+", "-", "*", "/"}


def calculate(a: float, op: str, b: float) -> float:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operator: {op!r}")


_PATTERN = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*$")


def evaluate(expression: str) -> float:
    """Evaluate expressions like '12 + 3' or '7.5 / 2.5'."""
    match = _PATTERN.match(expression)
    if not match:
        raise ValueError(f"Cannot parse expression: {expression!r}")
    a, op, b = match.groups()
    return calculate(float(a), op, float(b))


# TODO (stretch): percentages, powers, memory (M+ / MR), history of the last 5 results
