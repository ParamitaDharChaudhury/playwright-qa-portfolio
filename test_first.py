import pytest


@pytest.mark.parametrize("a, b, expected", [
    (10, 20, 30),
    (5, 5, 10),
    (100, 50, 150),
    (2, 3, 5),
    (0, 0, 0)
])
def test_addition(a, b, expected):
    result = a + b
    assert result == expected