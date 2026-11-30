from yacal.input import StringInput
from yacal.in2post import In2Post, Operator, Operand, Constant, Variable


def in2post(input: str) -> str:
    def op2str(op: Operator | Operand) -> str:
        if isinstance(op, Operator):
            return f"{op.lexical_item.token}({op.arity})"

        if isinstance(op, Constant):
            return op.lexical_item.token  # input constants will always have associated lex. item

        if isinstance(op, Variable):
            return op.name.token

        raise ValueError(f"Unexpected object: {op}")

    return ' '.join(op2str(op) for op in In2Post(StringInput(input)).rpn())


def test():
    for infix, postfix in {
        ""                              : "",
        "  \t\n\n\t   "                 : "",
        "1.234"                         : "1.234",
        "   1 + 2 * 3 "                 : "1 2 3 *(2) +(2)",
        " (1 + 2)*3"                    : "1 2 +(2) 3 *(2)",
        "-3"                            : "3 -(1)",
        "(-2) - 3"                      : "2 -(1) 3 -(2)",
        "(-2)-3"                        : "2 -(1) 3 -(2)",
        "pi*(1.234 + (x /= 10)) - 0.1"  : "pi 1.234 x 10 /=(2) +(2) *(2) 0.1 -(2)",
        "-3 + -2 * +3"                  : "3 -(1) 2 -(1) 3 +(1) *(2) +(2)",
        "  \n\n -3 * \n   \t20.1"       : "3 -(1) 20.1 *(2)",
        "log3 pi"                       : "3 pi log(2)",
        "3.14 * log 10 (pi + 1)"        : "3.14 10 pi 1 +(2) log(2) *(2)",
        "3.14 * log10 pi + 1"           : "3.14 10 pi log(2) *(2) 1 +(2)",
        "log5(10)"                      : "5 10 log(2)",
        "log5 10"                       : "5 10 log(2)",
        "2^20"                          : "2 20 ^(2)",
        "2^20!"                         : "2 20 !(1) ^(2)",
        "(2^20)!"                       : "2 20 ^(2) !(1)",
        "log10 -1"                      : "10 log(2) 1 -(2)",   # !!! unavoidable result...
        "log10(-1)"                     : "10 1 -(1) log(2)",   # ... must use parentheses
    }.items():
        assert in2post(infix) == postfix
