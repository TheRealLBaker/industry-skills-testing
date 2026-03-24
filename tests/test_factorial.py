import pytest
from mymath.factorial import factorial

# The return from the tests are essentially true or false. If true it passed, else it failed
def test_3():
    assert factorial(3) == 6

def test_5():
    assert factorial(5) == 120

def test_6():
    assert factorial(6) == 720

def test_negative():
    with pytest.raises(ValueError): # We are checking an exception here and not a value so can't just use an assert. Returns true of false of exceptions. Ensure the exceptions are raised under right conditions
        factorial(-1)