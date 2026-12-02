from calculator import add,substract,divide,multiply
import pytest

def test_add():
    assert add(30,40) == 70

def test_subtract():
    assert substract(25,13) == 12

def test_multiply():
    assert multiply(69,96) == 6624

def test_division():
    assert divide(33,11) == 3

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(39,0)

