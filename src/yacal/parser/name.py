"""
Yet Another CALculator: Parser: Name
"""

from typing import ClassVar

from yacal.input import Input

from .lexical_item import LexicalItem


class Name(LexicalItem):
    """
    An identifier
    """

    _ord_a: ClassVar[int] = ord('a')
    _ord_z: ClassVar[int] = ord('z')
    _ord_A: ClassVar[int] = ord('A')
    _ord_Z: ClassVar[int] = ord('Z')

    @staticmethod
    def is_alpha(char: str) -> bool:
        """
        :return: Whether \c char is alphabetical character
        """
        ord_char = ord(char)
        return (
            Name._ord_a <= ord_char and ord_char <= Name._ord_z or
            Name._ord_A <= ord_char and ord_char <= Name._ord_Z
        )

    def parse_rest(self, input: Input):
        while True:
            char = input.peek()
            if char is None or not Name.is_alpha(char):
                break

            self.token += input.read()
