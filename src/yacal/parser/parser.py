"""
Yet Another CALculator: Lexical items parser
"""

from typing import Iterator

from yacal.error import Error
from yacal.input import Input

from .lexical_item import LexicalItem
from .symbol import Symbol
from .number import Number
from .name import Name
from .eof import EoF


class Parser:
    """
    Input parser
    """

    class ParseError(Error):
        """
        Parse error
        """

        def __init__(self, msg: str, at: Input.Position):
            """
            :param msg: Error message
            :param at: Position of the parse error
            """
            super().__init__(f"Parse error at {at}: {msg}")
            self.at = at

    def __init__(self, input: Input):
        """
        :param input: Input
        """
        self.input = input

    def next(self) -> LexicalItem:
        """
        :return: Next lexical item from the input
        """
        while True:  # skip whitespaces
            next_char = self.input.peek()
            if next_char is None:  # EoF
                return EoF(begin=self.input.at())

            if next_char not in " \t\n":
                break

            self.input.read()

        if next_char in Symbol.characters:  # a symbol begins
            return Symbol.parse(self.input)

        if Number.is_digit(next_char):  # a number begins
            return Number.parse(self.input)

        if Name.is_alpha(next_char):  # an identifier begins
            return Name.parse(self.input)

        raise Parser.ParseError(
            f"unexpected lexical item 1st character: {next_char}",
            self.input.at(),
        )

    def lexical_items(self) -> Iterator[LexicalItem]:
        """
        Iterate lexical items from the input
        """
        while True:
            item = self.next()
            yield item

            if isinstance(item, EoF):  # EoF reached
                break
