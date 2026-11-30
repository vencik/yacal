"""
Yet Another CALculator: Known constants
"""

from typing import Optional
from math import pi, e

from yacal.parser import Name

from .constant import Constant


constants = {
    "pi"    : pi,
    "e"     : e,
}


def constant_from_name(name: Name) -> Optional[Constant]:
    """
    Create constant from well-known name
    :param name: Constant name
    :return: Constant by name if known, \c None otherwise
    """
    value = constants.get(name.token)
    if not value:
        return None

    return Constant(value, name)
