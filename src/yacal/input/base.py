"""
Yet Another CALculator: Input
"""

from typing import Optional
from abc import ABC, abstractmethod
from dataclasses import dataclass
from copy import copy


class Input(ABC):
    """
    Input for lexical analyser
    """

    @dataclass(kw_only=True)
    class Position:
        """
        Position in the input
        """
        offset: int
        line: int
        column: int

        def __str__(self) -> str:
            return f"offset {self.offset}: line {self.line}, column {self.column}"

    def __init__(self):
        self.position = Input.Position(offset=0, line=1, column=1)

    @abstractmethod
    def peek(self) -> Optional[str]:
        """
        Peek at the next character in the stream
        :return: Next character in the stream or \c None if at the EoF
        """

    def read(self) -> Optional[str]:
        """
        Read the next character out from the stream
        :return: Nect character in the stream or \c None if at the EoF
        """
        char = self.peek()
        if char:
            self.position.offset += 1

            if char == '\n':
                self.position.line += 1
                self.position.column = 0

            self.position.column += 1

        return char

    def at(self) -> Position:
        """
        Provide (input type-specific) current position in the input
        """
        return copy(self.position)
