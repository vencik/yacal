"""
Yet Another CALculator: Parser: Number
"""

from typing import ClassVar

from yacal.input import Input

from .lexical_item import LexicalItem


class Number(LexicalItem):
    """
    Number
    """

    _ord_0: ClassVar[int] = ord('0')
    _ord_9: ClassVar[int] = ord('9')

    value_type: type

    @staticmethod
    def is_digit(char: str) -> bool:
        """
        :return: Whether \c char is a numerical digit
        """
        ord_char = ord(char)
        return Number._ord_0 <= ord_char and ord_char <= Number._ord_9

    def parse_rest(self, input: Input):
        self.value_type = int
        while True:
            char = input.peek()
            if char is None:
                break

            if Number.is_digit(char):  # collect digits
                pass

            elif char == '.':  # floating point number
                self.value_type = float

            else:  # nothing else supported now
                break

            self.token += input.read()

    def value(self) -> int | float:
        """
        :return: Numeric value of the token
        """
        return self.value_type(self.token)
