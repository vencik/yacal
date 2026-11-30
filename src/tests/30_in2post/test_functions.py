from math import (
    log,
    pi, sin, cos, tan,
    asin, acos, atan, atan2,
    sinh, cosh, tanh,
    asinh, acosh, atanh,
)

import pytest

from yacal.input import Input
from yacal.parser import Name
from yacal.in2post import Constant
from yacal.in2post.functions import functions, Log


def fn(func: str, *args):
    pos = Input.Position(offset=0, line=1, column=1)  # lexical item position mockup
    fn = functions[func](Name(begin=pos, end=pos, token=func))
    args = (Constant(arg) for arg in args)
    return fn.calculate(*args).value()


def test_log():
    assert fn("ln", 10) == log(10)
    assert fn("log", 5, 10) == log(10, 5)


def test_log_0():
    with pytest.raises(Log.InvalidLogArgError):
        fn("log", 10, 0)

    with pytest.raises(Log.InvalidLogArgError):
        fn("ln", -1)


def test_trigonometric():
    assert fn("sin", 0.0) == 0.0
    assert fn("sin", pi) == sin(pi)
    assert fn("cos", 0.0) == cos(0.0)
    assert fn("tan", 1/2) == tan(1/2)
    assert fn("cot", 3/4) == 1.0 / tan(3/4)

    assert fn("asin", 1/8) == asin(1/8)
    assert fn("acos", -2/3) == acos(-2/3)
    assert fn("atan", 0.1) == atan(0.1)
    assert fn("acot", 2.4) == atan2(1, 2.4)

    assert fn("sinh", pi) == sinh(pi)
    assert fn("cosh", pi) == cosh(pi)
    assert fn("tanh", 1.23) == tanh(1.23)
    assert fn("coth", 2.34) == 1.0 / tanh(2.34)

    assert fn("asinh", 0.8) == asinh(0.8)
    assert fn("acosh", 1.7) == acosh(1.7)
    assert fn("atanh", 0.6) == atanh(0.6)
    assert fn("acoth", 1.5) == atanh(1.0 / 1.5)
