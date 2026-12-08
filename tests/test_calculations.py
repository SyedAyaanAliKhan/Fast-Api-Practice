import pytest
from app.calculations import add

@pytest.mark.parametrize("num1, num2, result", [
    (1,2,3),
    (2,2,4),
    (3,4,7)
])

def test_add(num1, num2, result):
    print("testing add function")
    assert add(num1, num2) == result