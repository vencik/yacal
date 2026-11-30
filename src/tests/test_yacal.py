from math import pi

from yacal.input import StringInput
from yacal.parser import Name
from yacal.in2post import In2Post, Variable
from yacal import Yacal


def test_eval_input():
    def eval(input: str):
        return Yacal(StringInput(input)).eval()

    for input, result in {
        "1+2"               : 3,
        "-3"                : -3,
        "2^10"              : 1024,
        "log10 10"          : 1,
        "ln e"              : 1,
        "ln(e)"             : 1,
        "log10 10^2"        : 2,    # power has higher priority than log
        "(log10 10)^2"      : 1,
    }.items():
        assert eval(input) == result


def test_evaluate():
    assert Yacal.evaluate("2 * (pi + 1.234) / 2^2") == 2 * (pi + 1.234) / 2**2


def test_eval_postfix():
    assert Yacal.evaluate("x = 0") == 0  # initial assignment

    postfix = list(In2Post.postfix_notation("x += 2"))

    assert Yacal(postfix).eval() == 2
    assert Yacal(postfix).eval() == 4
    assert Yacal(postfix).eval() == 6
    assert Yacal(postfix).eval() == 8
