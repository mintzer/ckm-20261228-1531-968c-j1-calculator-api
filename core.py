"""Core calculator functions."""

import math


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a: float, b: float) -> float:
    """Raise a to the power of b.

    Raises:
        ValueError: If the result is undefined or too large.
    """
    try:
        return math.pow(a, b)
    except (ValueError, OverflowError) as e:
        raise ValueError("Result is undefined or too large") from e


def modulo(a: float, b: float) -> float:
    """Return the remainder of a divided by b, with the sign of b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Cannot modulo by zero")
    return a % b


def sqrt(a: float) -> float:
    """Return the square root of a.

    Raises:
        ValueError: If a is negative.
    """
    if a < 0:
        raise ValueError("Cannot take the square root of a negative number")
    return math.sqrt(a)


def reciprocal(a: float) -> float:
    """Return the reciprocal of a, that is 1 divided by a.

    Raises:
        ZeroDivisionError: If a is zero.
    """
    return 1 / a


def double(a: float) -> float:
    """Return twice a, that is a multiplied by 2."""
    return a * 2


def triple(a: float) -> float:
    """Return three times a, that is a multiplied by 3."""
    return a * 3
