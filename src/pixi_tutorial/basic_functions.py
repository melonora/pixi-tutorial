"""Basic math utility functions."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def is_even(n: int) -> bool:
    """Return True if n is even, False otherwise."""
    if not isinstance(n, int):
        raise TypeError(f"Expected int, got {type(n).__name__}")
    return n % 2 == 0

def subtract(a: float, b: float) -> float:
    return a - b