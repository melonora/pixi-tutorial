"""Tests for math_utils module."""

import pytest
from pixi_tutorial.basic_functions import add, multiply, is_even


def test_add_integers():
    assert add(2, 3) == 5


def test_add_floats():
    assert add(1.1, 2.2) == pytest.approx(3.3)


def test_add_negative():
    assert add(-5, 3) == -2


def test_add_zero():
    assert add(0, 42) == 42


def test_multiply_basic():
    assert multiply(3, 4) == 12


def test_multiply_by_zero():
    assert multiply(99, 0) == 0


def test_multiply_negative():
    assert multiply(-2, 5) == -10


def test_multiply_floats():
    assert multiply(2.5, 4.0) == pytest.approx(10.0)


def test_is_even_true():
    assert is_even(4) is True


def test_is_even_false():
    assert is_even(7) is False


def test_is_even_zero():
    assert is_even(0) is True


def test_is_even_negative_even():
    assert is_even(-6) is True


def test_is_even_type_error():
    with pytest.raises(TypeError):
        is_even(3.5)
