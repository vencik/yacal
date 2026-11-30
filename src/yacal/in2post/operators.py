"""
Yet Another CALculator: Known operators
"""

from typing import ClassVar
from math import factorial

from yacal.error import Error
from yacal.parser import Symbol

from .operator import Operator
from .operand import Operand
from .constant import Constant


class Plus(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 20

    def calculate(self, *args):
        if self.arity == 1:
            return args[0]

        assert self.arity == 2
        return Constant(args[0].value() + args[1].value())


class Minus(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 20

    def calculate(self, *args):
        if self.arity == 1:
            return Constant(-args[0].value())

        assert self.arity == 2
        return Constant(args[0].value() - args[1].value())


class Prod(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 50

    def calculate(self, *args):
        return Constant(args[0].value() * args[1].value())


class Div(Operator):
    class DivisionByZeroError(Error):
        """
        Division by 0
        """
        def __init__(self, arg: Operand):
            super().__init__(f"Division by 0: {arg}")

    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 50

    def calculate(self, *args):
        try:
            return Constant(args[0].value() / args[1].value())

        except ZeroDivisionError as x:
            raise Div.DivisionByZeroError(args[1]) from x


class Power(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 75

    def calculate(self, *args):
        return Constant(args[0].value() ** args[1].value())


class PlusAssign(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 10

    def calculate(self, *args):
        result = Constant(args[0].value() + args[1].value())
        args[0].assign(result.value())
        return result


class MinusAssign(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 10

    def calculate(self, *args):
        result = Constant(args[0].value() - args[1].value())
        args[0].assign(result.value())
        return result


class ProdAssign(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 10

    def calculate(self, *args):
        result = Constant(args[0].value() * args[1].value())
        args[0].assign(result.value())
        return result


class DivAssign(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 10

    def calculate(self, *args):
        try:
            result = Constant(args[0].value() / args[1].value())

        except ZeroDivisionError as x:
            raise Div.DivisionByZeroError(args[1]) from x

        args[0].assign(result.value())
        return result


class PowerAssign(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 10

    def calculate(self, *args):
        result = Constant(args[0].value() ** args[1].value())
        args[0].assign(result.value())
        return result


class Factorial(Operator):
    default_arity:      ClassVar[int] = 1
    default_priority:   ClassVar[int] = 80

    def calculate(self, *args):
        return Constant(factorial(args[0].value()))


class Assign(Operator):
    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 10

    def calculate(self, *args):
        args[0].assign(args[1].value())
        return args[1]


operators = {
    "+"     : Plus,
    "-"     : Minus,
    "*"     : Prod,
    "/"     : Div,
    "^"     : Power,
    "+="    : PlusAssign,
    "-="    : MinusAssign,
    "*="    : ProdAssign,
    "/="    : DivAssign,
    "^="    : PowerAssign,
    "!"     : Factorial,
    "="     : Assign,
}


def operator_from_symbol(symbol: Symbol, infix: bool) -> Operator:
    """
    Create operator from well-known symbol
    :param symbol: Operation symbol
    :param infix: Whether the operator is infix
    :return: Operator (exception is thrown on unknown symbol)
    """
    try:
        op = operators[symbol.token](symbol)  # type: ignore

    except ValueError:
        raise ValueError(f"Failed to create operator, unknown symbol {symbol.token} (for {symbol})")

    if op.__class__ in (Plus, Minus) and not infix:  # solve unary +/- arity & priority
        op.arity = 1
        op.priority = 90

    return op
