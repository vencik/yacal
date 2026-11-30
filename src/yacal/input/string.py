"""
Yet Another CALculator: String input
"""

from typing import Optional

from .base import Input


class StringInput(Input):
    """
    Input for lexical analyser (a simple string)
    """

    def __init__(self, string: str):
        """
        :param string: Input string
        """
        super().__init__()
        self.string = string

    def peek(self) -> Optional[str]:
        return self.string[self.position.offset] \
            if self.position.offset < len(self.string) else None
