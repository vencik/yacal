"""
Yet Another CALcualtor: Operator
"""

from typing import ClassVar
from abc import abstractmethod

from yacal.parser import LexicalItem

from .operand import Operand


class Operator:
    """
    Operator
    """

    default_arity:      ClassVar[int] = 0  # shall be set by descendants
    default_priority:   ClassVar[int] = 0  # ditto

    def __init__(self, lexical_item: LexicalItem):
        """
        :param lexical_item: Operator lexical item
        """
        self.lexical_item = lexical_item
        self.arity = self.__class__.default_arity
        self.priority = self.__class__.default_priority

    @abstractmethod
    def calculate(self, *args: Operand):
        """
        Given operands, calculate the result
        """

    def __str__(self):
        return f"Operator({self.lexical_item}, arity: {self.arity}, priority: {self.priority})"
