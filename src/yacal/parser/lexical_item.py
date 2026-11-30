"""
Yet Another CALculator: Parser: Lexical items
"""

from typing import Optional
from abc import abstractmethod
from dataclasses import dataclass

from yacal.input import Input


@dataclass(kw_only=True, init=False)
class LexicalItem:
    """
    Lexical item base class
    """

    begin: Input.Position
    end: Optional[Input.Position]
    token: str

    def __init__(
        self,
        begin: Input.Position,
        end: Optional[Input.Position] = None,
        token: str = "",
    ):
        self.begin = begin
        self.end = end or begin
        self.token = token

    @classmethod
    def parse(cls, input: Input) -> LexicalItem:
        """
        Parse lexical item from the input
        Adds the 1st character to the item token and sets begin and end
        (after returning from \c parse_rest, which is supposed to parse the rest
        of the lexical item).
        :param input: Input
        """
        # 1st character always belongs to the lexical item
        item = cls(begin=input.at(), token=input.read())  # type: ignore
        item.parse_rest(input)
        item.end = input.at()
        return item

    @abstractmethod
    def parse_rest(self, input: Input):
        """
        Parse lexical item from input (all that follows the 1st character)
        """

    def __str__(self) -> str:
        return f"{self.__class__.__name__}(\"{self.token}\" at {self.begin})"
