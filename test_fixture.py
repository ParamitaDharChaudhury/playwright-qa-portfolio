import pytest


@pytest.fixture
def sample_data():
    print("\nPreparing test data")
    return [10, 20, 30]


def test_total(sample_data):
    result = sum(sample_data)

    assert result == 60
