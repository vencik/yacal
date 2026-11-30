"""
Yet Another CALculator: Parser: End of file (input)
"""

from yacal.input import Input

from yacal.input import Input

from .lexical_item import LexicalItem


class EoF(LexicalItem):
    """
    End of file (input)
    """

    def parse_rest(self, input: Input):
        """
        The method shall never be called
        """
        raise NotImplementedError("Method shan't be ever called")
