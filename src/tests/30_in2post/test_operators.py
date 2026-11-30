import pytest

from yacal.input import Input
from yacal.parser import Symbol, Name
from yacal.in2post import Constant, Variable
from yacal.in2post.operators import operators, Div


def op(operator: str, arity: int, *args):
    pos = Input.Position(offset=0, line=1, column=1)  # lexical item position mockup
    op = operators[operator](Symbol(begin=pos, end=pos, token=operator))
    op.arity = arity

    assignment = operator[-1] == '='
    if assignment:
        x = Variable(Name(begin=pos, end=pos, token="x"))
        x.assign(args[0])
        arguments = (x,)
        args = args[1:]
    else:
        arguments = tuple()

    arguments += tuple(Constant(arg) for arg in args)
    result = op.calculate(*arguments).value()

    if assignment:
        assert x.value() == result

    return result


def test():
    for operand, arity, args, result in (
        ("+",   1,  (10,),          10),
        ("-",   1,  (10.123,),      -10.123),
        ("+",   2,  (1, 2),         3),
        ("+",   2,  (1, 2.1),       3.1),
        ("-",   2,  (1, 2.1),       -1.1),
        ("*",   2,  (3, 4.5),       13.5),
        ("/",   2,  (5.2, 2),       2.6),
        ("^",   2,  (2, 3),         8),
        ("+=",  2,  (3, 4),         7),
        ("-=",  2,  (3, 4),         -1),
        ("*=",  2,  (3, 4),         12),
        ("/=",  2,  (4, 2),         2),
        ("^=",  2,  (4, 2),         16),
        ("!",   1,  (4,),           24),
        ("=",   2,  (123, 456),     456),
    ):
        assert op(operand, arity, *args) == result


def test_div_by_0():
    with pytest.raises(Div.DivisionByZeroError):
        op("/", 2, 1, 0)

    with pytest.raises(Div.DivisionByZeroError):
        op("/=", 2, 1, 0)
