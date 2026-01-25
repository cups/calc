# simple arithmetical functions created with github copilot 
# uses tdd
from decimal import Decimal, ROUND_HALF_EVEN

PRECISION = 2
MAX_VALUE = 10**18

def _validate_operands(a, b):
    try:
        _ = a + 0
        _ = b + 0
    except TypeError:
        raise ValueError("Error NaN")
    if abs(a) > MAX_VALUE or abs(b) > MAX_VALUE:
        raise ValueError("Value exceeds maximum")

def _to_decimal(x):
    return Decimal(str(x))

def _quantize_result(dec):
    fmt = '0.' + '0' * PRECISION if PRECISION > 0 else '0'
    return float(dec.quantize(Decimal(fmt), rounding=ROUND_HALF_EVEN))

from typing import Union

def add(a: Union[int, float], b: Union[int, float]) -> float:
    _validate_operands(a, b)
    if isinstance(a, float) or isinstance(b, float):
        res = _to_decimal(a) + _to_decimal(b)
        return _quantize_result(res)
    return a + b

def minus(a: Union[int, float], b: Union[int, float]) -> float:
    _validate_operands(a, b)
    if isinstance(a, float) or isinstance(b, float):
        res = _to_decimal(a) - _to_decimal(b)
        return _quantize_result(res)
    return a - b

def multiply(a: Union[int, float], b: Union[int, float]) -> float:
    _validate_operands(a, b)
    if isinstance(a, float) or isinstance(b, float):
        res = _to_decimal(a) * _to_decimal(b)
        return _quantize_result(res)
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    _validate_operands(a, b)
    if b == 0:
        raise ZeroDivisionError("division by zero")
    res = _to_decimal(a) / _to_decimal(b)
    return _quantize_result(res)

def percent(a: Union[int, float], b: Union[int, float]) -> float:
    _validate_operands(a, b)
    res = _to_decimal(a) * _to_decimal(b) / Decimal('100')
    return _quantize_result(res)

def percent_add(a: Union[int, float], b: Union[int, float]) -> float:
    # Add b percent of a to a
    return add(a, percent(a, b))

def percent_minus(a: Union[int, float], b: Union[int, float]) -> float:
    # Subtract b percent of a from a
    return minus(a, percent(a, b))
