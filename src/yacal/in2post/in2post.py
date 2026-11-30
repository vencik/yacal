"""
Yet Another CALculator: Infix-to-postfix notation convertor
"""

from typing import Optional, Iterator
from dataclasses import dataclass

from yacal.error import Error
from yacal.input import Input, StringInput
from yacal.parser import Parser, LexicalItem, EoF, Symbol, Number, Name

from .operator import Operator
from .operand import Operand
from .constant import Constant
from .variable import Variable
from .constants import constant_from_name
from .functions import function_from_name
from .operators import operator_from_symbol


class In2Post:
    """
    Infix-to-postfix notation convertor

    Uses Dijkstra's shunting yard algorithm to convert math. expression in the common infix
    notation to postfix notation (aka reverse Polish notation: RPN).
    It also does formal analysis of the input and converts lexical items to specific
    operations / operands.
    """

    class FormalError(Error):
        """
        Formal error
        """

        def __init__(self, msg: str, at: Input.Position):
            """
            :param msg: Message
            :param position: Position in the input
            """
            super().__init__(f"Formal error at {at}: {msg}")
            self.at = at

    @dataclass(kw_only=True)
    class Parenthesis:
        """
        Parenthesis (for nesting matching)
        """
        symbol: Symbol
        opening: bool

    def __init__(self, input: Input):
        """
        :param input: Input
        """
        self.input = input
        self.stack: list[Operator | In2Post.Parenthesis] = []

    def _push(self, op: Operator | Parenthesis):
        """
        Push operator to the stack
        :param op: Operator or opening parenthesis
        """
        assert isinstance(op, Operator) or (isinstance(op, In2Post.Parenthesis) and op.opening)
        self.stack.append(op)

    def _top(self) -> Operator | Parenthesis:
        """
        :return: Top of stack (assumed non-empty)
        """
        assert self.stack
        return self.stack[-1]

    def _pop(self) -> Operator | Parenthesis:
        """
        Pop operator from stack (assumed non-empty)
        :return: Operator (from the stack top)
        """
        assert self.stack
        return self.stack.pop(-1)

    def _lexical_item2op(
        self,
        lexical_item: LexicalItem,
        last_operand: bool,
    ) -> Operator | Operand | Parenthesis:
        """
        Convert lexical item to operator, operand or parenthesis
        :param lexical_item: Lexical item
        :param last_operand: Whether the previous item resulted in an operand or not
        """
        if isinstance(lexical_item, Number):
            return Constant.from_number(lexical_item)

        if isinstance(lexical_item, Symbol):
            if lexical_item.token == '(':  # opening parenthesis
                return In2Post.Parenthesis(symbol=lexical_item, opening=True)

            if lexical_item.token == ')':  # closing parenthesis
                return In2Post.Parenthesis(symbol=lexical_item, opening=False)

            return operator_from_symbol(lexical_item, infix=last_operand)

        if isinstance(lexical_item, Name):
            fn = function_from_name(lexical_item)
            if fn:  # known function
                return fn

            const = constant_from_name(lexical_item)
            if const:  # known constant
                return const

            return Variable(lexical_item)

        raise In2Post.FormalError(
            f"unexpected lexical item {lexical_item}",
            self.input.at(),
        )

    def _handle_nesting(self, parenthesis: Parenthesis) -> Iterator[Operator]:
        """
        Handle parenthesis in the input
        :param parenthesis: Parenthesis
        """
        assert isinstance(parenthesis, In2Post.Parenthesis)

        if parenthesis.opening:  # push opening parenthesis to stack
            self._push(parenthesis)
            return

        # Closing parenthesis, pop all operators from stack till matching reached
        match_found = False
        while self.stack:
            op = self._pop()
            match_found = isinstance(op, In2Post.Parenthesis)
            if match_found:  # matching opening parenthesis found, done
                break

            yield op  # type: ignore

        if not match_found:  # matching opening parenthesis wasn't found
            raise In2Post.FormalError(
                f"opening parentheses not found for {parenthesis.symbol.begin}",
                self.input.at(),
            )

    def _handle_operator(self, op: Operator) -> Iterator[Operator]:
        """
        Handle operator in the input
        :param op: Operator
        """
        while self.stack:
            top = self._top()
            if isinstance(top, In2Post.Parenthesis):  # nesting bottom reached
                break

            assert isinstance(top, Operator)
            if top.priority < op.priority:  # lower priority operator reached
                break

            # Produce stacked operator to output
            yield self._pop()  # type: ignore

        self._push(op)

    def _flush(self) -> Iterator[Operator]:
        """
        Flush operator stack up at EoF
        """
        while self.stack:
            op = self._pop()
            if isinstance(op, In2Post.Parenthesis):  # error unmatched parentheses
                raise In2Post.FormalError(
                    f"missing right parentheses at EoF for {op.symbol.begin}",
                    self.input.at(),
                )

            yield op

    def rpn(self) -> Iterator[Operator | Operand]:
        """
        Produce postfix notation (RPN) of the input
        :return: Next operator or operand
        """
        last_operand = False  # last lexical item from the input was an operand

        for lexical_item in Parser(self.input).lexical_items():
            if isinstance(lexical_item, EoF):  # at EoF, finish
                break

            op = self._lexical_item2op(lexical_item, last_operand)

            last_operand = isinstance(op, Operand)
            if last_operand:  # send operands straight to output
                yield op  # type: ignore

            elif isinstance(op, In2Post.Parenthesis):
                yield from self._handle_nesting(op)
                last_operand = not op.opening  # closing parenthesis stands for an operand

            elif isinstance(op, Operator):  # resolve operator priority
                yield from self._handle_operator(op)

        yield from self._flush()

    @staticmethod
    def postfix_notation(input: str) -> Iterator[Operator | Operand]:
        """
        Convenience function for producing RPN of input
        :param input: Mathematical expression in infix form
        :return: Postfix notation of the expression
        """
        return In2Post(StringInput(input)).rpn()
