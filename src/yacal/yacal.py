"""
Yet Another CALculator: Evaluator of mathematical expressions
"""

from typing import Any, Iterable

from yacal.error import Error
from yacal.input import Input, StringInput
from yacal.in2post import In2Post, Operand, Operator


class Yacal:
    """
    Yet Another CALculator: (postfix notation) mathematical expression evaluator

    Uses simple push-down automaton to evaluate math. expression in postfix
    (aka reverse Polish notation, RPN).
    """

    class EvaluationError(Error):
        """
        Evaluation error
        """
        def __init__(self, msg: str):
            super().__init__(f"Evaluation error: {msg}")

    def __init__(self, input_or_opiter: Input | Iterable[Operator | Operand]):
        """
        :param input: Input
        """
        self.input_or_opiter = input_or_opiter
        self.stack: list[Operand] = []

    def _push(self, op: Operand):
        """
        Push operand to operand stack
        """
        self.stack.append(op)

    def _pop(self, cnt: int):
        """
        Pop cnt operands from operand stack
        """
        result = self.stack[-cnt:]
        self.stack = self.stack[:-cnt]
        return result

    def eval(self) -> Any:
        """
        :return: Value of the expression in the input
        """
        opiter = self.input_or_opiter
        if isinstance(opiter, Input):
            opiter = In2Post(opiter).rpn()

        for op in opiter:
            if isinstance(op, Operand):  # push to operand stack
                self._push(op)

            elif isinstance(op, Operator):  # calculate operation over stacked operands
                if len(self.stack) < op.arity:  # not enough operands
                    raise Yacal.EvaluationError(
                        f"not enough arguments for {op} (stack size is {len(self.stack)})",
                    )

                operands = self._pop(op.arity)
                result = op.calculate(*operands)
                self._push(result)

            else:  # noting else is expectable
                raise RuntimeError(f"Logic error: Unexpected item: {op}")

        if len(self.stack) != 1:
            raise Yacal.EvaluationError(
                f"evaluation finished, yet stack size is {len(self.stack)} != 1",
            )

        return self.stack[0].value()  # result

    @staticmethod
    def evaluate(input: str | Iterable[Operator | Operand]) -> Any:
        """
        Convenience evaluation method
        :param input: String input or expression in postfix notation
        :return: Input evaluation
        """
        return Yacal(StringInput(input) if isinstance(input, str) else input).eval()
