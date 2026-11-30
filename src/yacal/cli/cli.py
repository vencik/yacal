"""
Yet Another CALculator: CLI
"""

from typing import Any, Iterator, Callable
from sys import stdin, argv
import readline
from importlib import import_module
from functools import partial

from yacal import Yacal, Error
from yacal.input import StringInput
from yacal.in2post import In2Post, Operator, Operand, Constant, Variable


def evaluate(input: str) -> Any:
    """
    Evaluate input
    """
    return Yacal.evaluate(input)


def infix2postfix(infix: str) -> Iterator[Operator | Operand]:
    """
    Convert infix notation to postfix notation
    :param infix: Infix notation expression
    :return: Postfix notation expression
    """
    return In2Post.postfix_notation(infix)


def infix2postfix_str(infix: str) -> str:
    """
    Print postfix notation only
    :param infix: Infix notation expression
    :return: Postfix notation expression (in printable form)
    """
    def op2str(op: Operator | Constant | Variable) -> str:
        if isinstance(op, Operator) or isinstance(op, Constant):
            return op.lexical_item.token  # type: ignore

        assert isinstance(op, Variable)
        return op.name.token

    return ' '.join(op2str(op) for op in infix2postfix(infix))  # type: ignore


def lines() -> Iterator[str]:
    """
    Enables line editting in interactive terminal
    """
    if stdin.isatty():  # interactive
        while True:
            try:
                yield input("> ")

            except (EOFError, KeyboardInterrupt):
                return

    yield from stdin


def lines_action(action: Callable[[str], Any]):
    """
    Call action on each (nonempty) input line
    :param action: Action per input line
    """
    for line in (l.strip() for l in lines()):
        if not line:  # skip empty lines
            continue

        try:
            print(action(line))

        except Error as x:
            print(x)


def plot_fn():
    """
    Plot graph of a function
    """
    try:
        plot = getattr(import_module("yacal.cli.plot"), "plot")

    except ImportError as ex:
        raise Error("Plotting not supported, missing dependencies (matplotlib)") from ex

    f_x = input("f(x) = ")
    x_min = input("x_min = ")
    x_max = input("x_max = ")
    step = input("step = ")

    fx = list(infix2postfix(f_x))
    next_x = list(infix2postfix(f"x += ({step})"))
    x = Yacal.evaluate(f"x = ({x_min})")
    xmax = Yacal.evaluate(x_max)  # NOTE: could be evaluated dynamically allowing variables...

    xs: list[int | float] = []
    ys: list[int | float] = []
    while x <= xmax:  # NOTE: ... here (from postfix notation)
        try:
            ys.append(Yacal.evaluate(fx))
            xs.append(x)

        except Error as ex:
            print(ex)

        x = Yacal.evaluate(next_x)

    plot(xs, ys)


def help():
    print(f"""
Usage: {__file__} [command]

Commands:
    help            Prints help and exits
    evaluate        Evaluate mathematical expressions (the default)
    in2post         Converts infix math. expressions to postfix notation
    plot            Plots graph of given function (if matplotlib is installed)
""")


def main() -> int:
    {
        "help"      : help,
        "evaluate"  : partial(lines_action, evaluate),
        "in2post"   : partial(lines_action, infix2postfix_str),
        "plot"      : plot_fn,
    }.get(argv[1] if len(argv) > 1 else "", partial(lines_action, evaluate))()
    return 0
