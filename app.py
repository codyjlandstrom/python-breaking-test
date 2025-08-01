# app.py
def divide(x, y):
    return x / y

# test_app.py
import pytest
from app import divide

def test_divide_by_zero():
    divide(5, 0)  # Will raise ZeroDivisionError
