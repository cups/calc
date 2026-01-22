# simple calculator created with github copilot 
# uses tdd
from decimal import Decimal, ROUND_HALF_EVEN


class Calculator:
    def __init__(self, precision=2, max_value=10**18):
        self.set_precision(precision)
        self.max_value = max_value

    def set_precision(self, precision):
        if not isinstance(precision, int) or precision < 0:
            raise ValueError("precision must be a non-negative integer")
        self.precision = precision

    def _validate_operands(self, a, b):
        try:
            _ = a + 0
            _ = b + 0
        except TypeError:
            raise ValueError("Error NaN")
        # check max value
        if abs(a) > self.max_value or abs(b) > self.max_value:
            raise ValueError("Value exceeds maximum")

    def _to_decimal(self, x):
        return Decimal(str(x))

    def _quantize_result(self, dec):
        fmt = '0.' + '0' * self.precision if self.precision > 0 else '0'
        return float(dec.quantize(Decimal(fmt), rounding=ROUND_HALF_EVEN))

    def add(self, a, b):
        self._validate_operands(a, b)
        if isinstance(a, float) or isinstance(b, float):
            res = self._to_decimal(a) + self._to_decimal(b)
            return self._quantize_result(res)
        return a + b

    def minus(self, a, b):
        self._validate_operands(a, b)
        if isinstance(a, float) or isinstance(b, float):
            res = self._to_decimal(a) - self._to_decimal(b)
            return self._quantize_result(res)
        return a - b

    def multiply(self, a, b):
        self._validate_operands(a, b)
        if isinstance(a, float) or isinstance(b, float):
            res = self._to_decimal(a) * self._to_decimal(b)
            return self._quantize_result(res)
        return a * b


# module-level convenience instance and functions for backward compatibility
_default_calc = Calculator()


def add(a, b):
    return _default_calc.add(a, b)


def minus(a, b):
    return _default_calc.minus(a, b)


def multiply(a, b):
    return _default_calc.multiply(a, b)
