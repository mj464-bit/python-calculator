import pytest
from calculator.operations import add, subtract, multiply, divide

# Parameterized tests for addition
@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (-1, -1, -2),
    (0, 0, 0),
    (100, 200, 300),
])
def test_add(a, b, expected):
    assert add(a, b) == expected

# Parameterized tests for subtraction
@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 5),
    (-1, -1, 0),
    (0, 0, 0),
    (100, 200, -100),
])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected

# Parameterized tests for multiplication
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (-2, 3, -6),
    (0, 100, 0),
    (7, 7, 49),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected

# Parameterized tests for division
@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (-6, 3, -2),
    (0, 5, 0),
    (7, 2, 3.5),
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected

# Test division by zero
def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero."):
        divide(10, 0)
        
from unittest.mock import patch
from calculator.repl import run, get_number

# Test get_number with valid input
def test_get_number_valid():
    with patch("builtins.input", return_value="5"):
        assert get_number("Enter a number: ") == 5.0

# Test get_number with invalid then valid input
def test_get_number_invalid_then_valid():
    with patch("builtins.input", side_effect=["abc", "10"]):
        assert get_number("Enter a number: ") == 10.0

# Test valid operation
def test_run_addition():
    with patch("builtins.input", side_effect=["1", "5", "3", "q"]):
        run()

# Test invalid operation choice
def test_run_invalid_choice():
    with patch("builtins.input", side_effect=["9", "q"]):
        run()

# Test division by zero in repl
def test_run_division_by_zero():
    with patch("builtins.input", side_effect=["4", "10", "0", "q"]):
        run()