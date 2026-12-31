import pytest

def test_api_validation():
    actual = 200
    expected = 200
    assert actual == expected


products = ["Laptop", "Mobile", "Tablet"]
def test_product_validation():
    assert "Laptop" in products

response_time = 1.8
threshold = 3

def test_response_time_validation():
    assert response_time < threshold


def test_exception_validation():
    with pytest.raises(ValueError):
        int("selenium")

def validate_timeout(timeout):
    if timeout <= 0:
        raise ValueError("Timeout must be positive")
    return timeout

def test_validate_timeout():
    with pytest.raises(ValueError, match="Timeout must be positive"):
        validate_timeout(-5)


