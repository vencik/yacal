"""
Yet Another CALcualtor: Variable operand
"""

from typing import ClassVar, Any, Optional

from yacal.error import Error
from yacal.parser import Name

from .operand import Operand


class Variable(Operand):
    """
    Variable operand
    """

    class NotYetInitialisedError(Error):
        """
        Variable not yet initialised
        """

    table: ClassVar[dict[str,Any]] = {}

    def __init__(self, name: Name):
        self.name = name

    def value(self):
        """
        Value is fetched from variables table
        """
        token = self.name.token
        val = self.__class__.table.get(token)
        if val is None:
            raise Variable.NotYetInitialisedError(
                f"Variable {token} (from {self.name}) wasn't initialised yet"
            )

        return val

    def assign(self, value):
        """
        Assign value to the variable
        """
        self.__class__.table[self.name.token] = value

    def __str__(self):
        return f"Variable(from {self.name}, value: {self.__class__.table.get(self.name.token)})"
