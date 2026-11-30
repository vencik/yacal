from math import pi, e

from yacal.input import Input
from yacal.parser import Name
from yacal.in2post.constants import constant_from_name


def test():
    pos = Input.Position(offset=0, line=1, column=1)  # position mockup

    for const, value in {
        "pi"    : pi,
        "e"     : e,
    }.items():
        assert constant_from_name(Name(begin=pos, token=const)).value() == value
