from yacal.input import Input, StringInput
from yacal.parser import Parser, Number, Symbol, Name, EoF


def test():
    #                    0         1         2          3         4         5
    #                    01234567890123456789012345678 9012345678901234567890123456789
    input = StringInput("  1 * 2.345 + (x += 3.76-2) \n/pi    ")
    items = list(Parser(input).lexical_items())

    assert items == [
        Number(
            begin=Input.Position(offset=2, line=1, column=3),
            end=Input.Position(offset=3, line=1, column=4),
            token="1",
        ),
        Symbol(
            begin=Input.Position(offset=4, line=1, column=5),
            end=Input.Position(offset=5, line=1, column=6),
            token="*",
        ),
        Number(
            begin=Input.Position(offset=6, line=1, column=7),
            end=Input.Position(offset=11, line=1, column=12),
            token="2.345",
        ),
        Symbol(
            begin=Input.Position(offset=12, line=1, column=13),
            end=Input.Position(offset=13, line=1, column=14),
            token="+",
        ),
        Symbol(
            begin=Input.Position(offset=14, line=1, column=15),
            end=Input.Position(offset=15, line=1, column=16),
            token="(",
        ),
        Name(
            begin=Input.Position(offset=15, line=1, column=16),
            end=Input.Position(offset=16, line=1, column=17),
            token="x",
        ),
        Symbol(
            begin=Input.Position(offset=17, line=1, column=18),
            end=Input.Position(offset=19, line=1, column=20),
            token="+=",
        ),
        Number(
            begin=Input.Position(offset=20, line=1, column=21),
            end=Input.Position(offset=24, line=1, column=25),
            token="3.76",
        ),
        Symbol(
            begin=Input.Position(offset=24, line=1, column=25),
            end=Input.Position(offset=25, line=1, column=26),
            token="-",
        ),
        Number(
            begin=Input.Position(offset=25, line=1, column=26),
            end=Input.Position(offset=26, line=1, column=27),
            token="2",
        ),
        Symbol(
            begin=Input.Position(offset=26, line=1, column=27),
            end=Input.Position(offset=27, line=1, column=28),
            token=")",
        ),
        Symbol(
            begin=Input.Position(offset=29, line=2, column=1),
            end=Input.Position(offset=30, line=2, column=2),
            token="/",
        ),
        Name(
            begin=Input.Position(offset=30, line=2, column=2),
            end=Input.Position(offset=32, line=2, column=4),
            token="pi",
        ),
        EoF(
            begin=Input.Position(offset=36, line=2, column=8),
            end=None,
            token="",
        )
    ]

    assert items[0].value_type is int
    assert items[2].value_type is float
    assert items[7].value_type is float
    assert items[9].value_type is int
