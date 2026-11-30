"""
Yet Another CALculator: Parser: Symbol
"""

from typing import ClassVar

from yacal.input import Input

from .lexical_item import LexicalItem


class Symbol(LexicalItem):
    """
    Symbol
    """

    characters: ClassVar[str] = "+-*/^!=()"  # add further symbols if need be

    def parse_rest(self, input: Input):
        char1 = self.token[0]
        if char1 in "!=()":  # single character symbols
            return

        if char1 in "+-*/^" and input.peek() == "=":  # assignment
            self.token += input.read()
            return

        return  # end of symbol parsing
