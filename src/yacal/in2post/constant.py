"""
Yet Another CALcualtor: Constant operand
"""

from typing import Optional

from yacal.parser import LexicalItem, Number

from .operand import Operand


class Constant(Operand):
    """
    Constant operand
    """

    def __init__(self, value, lexical_item: Optional[LexicalItem] = None):
        self._value = value
        self.lexical_item = lexical_item

    def value(self):
        """
        Value is cached
        """
        return self._value

    def assign(self, value):
        """
        Assignment to a constant is forbidden
        """
        source = f"{self.lexical_item}" if self.lexical_item else "interim calculation result"
        raise ValueError(f"Can't assign value to constant (from {source})")

    @classmethod
    def from_number(cls, number: Number):
        return cls(number.value(), number)

    def __str__(self):
        source = f"{self.lexical_item}" if self.lexical_item else "interim calculation result"
        return f"Constant(from {source}, value: {self.value()})"
