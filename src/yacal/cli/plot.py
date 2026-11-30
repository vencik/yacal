"""
Yet Another CALculator: CLI: function graph plotting
"""

from typing import Iterable

import matplotlib.pyplot as plt


def plot(x: Iterable[float], y: Iterable[float]):
    """
    Plot graph of a function defined by y = f(x) points
    :param x: X axis alues
    :param y: Y axis values
    """
    plt.plot(x, y, marker=None, linestyle='-', color="blue")  # type: ignore
    plt.grid(visible=True, axis="both")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.show()
