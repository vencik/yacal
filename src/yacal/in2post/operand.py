"""
Yet Another CALcualtor: Operand
"""

from abc import abstractmethod


class Operand:
    """
    Operand
    """

    @abstractmethod
    def value(self):
        """
        Evaluate operand
        """

    @abstractmethod
    def assign(self, value):
        """
        Assign value to operand (if supported)
        :param value: Operand new value
        """
