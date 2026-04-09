"""Shared pytest fixtures."""

import pytest


@pytest.fixture
def sample_numbers():
    """Provide a small list of numbers for parametric tests."""
    return [0, 1, 2, 10, -3, 100]
