"""
Yet Another CALculator: Known functions
"""

from typing import Optional, ClassVar, Any
from math import (
    log,
    sin, cos, tan,
    asin, acos, atan, atan2,
    sinh, cosh, tanh,
    asinh, acosh, atanh,
)

from yacal.error import Error
from yacal.parser import Name

from .function import Function
from .operand import Operand
from .constant import Constant


class Log(Function):
    class InvalidLogArgError(Error):
        """
        Taking logarithm of a non-positive value
        """
        def __init__(self, base: Any, arg: Operand):
            super().__init__(f"Invalid logarithm arguments: base {base}, argument {arg}")

    default_arity:      ClassVar[int] = 2
    default_priority:   ClassVar[int] = 70

    def calculate(self, *args):
        try:
            return Constant(log(args[1].value(), args[0].value()))

        except ValueError as x:
            raise Log.InvalidLogArgError(*args) from x


class Ln(Function):
    default_arity:      ClassVar[int] = 1
    default_priority:   ClassVar[int] = 70

    def calculate(self, *args):
        try:
           return Constant(log(args[0].value()))

        except ValueError as x:
            raise Log.InvalidLogArgError("e", args[0]) from x


class TrigonometricMeta(type):
    """
    Metaclass for trigonometric functions
    """
    class InvalidTrigonometricFnArgError(Error):
        """
        Invalid argument of trigonometric function
        """
        def __init__(self, arg: Operand):
            super().__init__(f"Invalid trigonometric function argument: {arg}")

    def __new__(mcs, name, bases, namespace, fn, **kwargs):
        def calculate(self, *args):
            try:
                return Constant(fn(args[0].value()))

            except (ValueError, ZeroDivisionError) as x:
                raise TrigonometricMeta.InvalidTrigonometricFnArgError(args[0]) from x

        namespace["default_arity"] = 1
        namespace["default_priority"] = 70
        namespace["calculate"] = calculate
        return super().__new__(mcs, name, bases, namespace, **kwargs)

class Sin(Function, metaclass=TrigonometricMeta, fn=sin): pass
class Cos(Function, metaclass=TrigonometricMeta, fn=cos): pass
class Tan(Function, metaclass=TrigonometricMeta, fn=tan): pass
class Cot(Function, metaclass=TrigonometricMeta, fn=lambda x: 1.0 / tan(x)): pass

class Asin(Function, metaclass=TrigonometricMeta, fn=asin): pass
class Acos(Function, metaclass=TrigonometricMeta, fn=acos): pass
class Atan(Function, metaclass=TrigonometricMeta, fn=atan): pass
class Acot(Function, metaclass=TrigonometricMeta, fn=lambda x: atan2(1, x)): pass

class Sinh(Function, metaclass=TrigonometricMeta, fn=sinh): pass
class Cosh(Function, metaclass=TrigonometricMeta, fn=cosh): pass
class Tanh(Function, metaclass=TrigonometricMeta, fn=tanh): pass
class Coth(Function, metaclass=TrigonometricMeta, fn=lambda x: 1.0 / tanh(x)): pass

class Asinh(Function, metaclass=TrigonometricMeta, fn=asinh): pass
class Acosh(Function, metaclass=TrigonometricMeta, fn=acosh): pass
class Atanh(Function, metaclass=TrigonometricMeta, fn=atanh): pass
class Acoth(Function, metaclass=TrigonometricMeta, fn=lambda x: atanh(1.0 / x)): pass


functions = {
    "ln"    : Ln,
    "log"   : Log,
    "sin"   : Sin,
    "cos"   : Cos,
    "tan"   : Tan,
    "cot"   : Cot,
    "asin"  : Asin,
    "acos"  : Acos,
    "atan"  : Atan,
    "acot"  : Acot,
    "sinh"  : Sinh,
    "cosh"  : Cosh,
    "tanh"  : Tanh,
    "coth"  : Coth,
    "asinh" : Asinh,
    "acosh" : Acosh,
    "atanh" : Atanh,
    "acoth" : Acoth,
}


def function_from_name(name: Name) -> Optional[Function]:
    """
    Create function from well-known name
    :param name: Operation name
    :return: Function or None if function name isn't known
    """
    op_cls = functions.get(name.token)
    if op_cls is None:
        return None

    return op_cls(name)  # type: ignore
