import ast
import math
import operator
import re

MAX_LENGTH = 200
MAX_BITS = 10_000  # stops inputs like 9**9**9 from freezing the program

_CHARACTERS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫×÷−", "01234567890123456789.*/-")
_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_FUNCTIONS = {"sqrt": math.sqrt, "abs": abs, "log": math.log, "log10": math.log10}


class CalculatorError(ValueError):
    """The expression cannot be evaluated safely."""


def _normalize(expression: str) -> str:
    text = expression.translate(_CHARACTERS).replace("٬", "").replace("٪", "%")
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text)  # 240,000 -> 240000
    return text.replace("^", "**").replace("%", "/100 ").strip()


def _check(value):
    if isinstance(value, complex):
        raise CalculatorError("result is not a real number")
    if isinstance(value, float) and not math.isfinite(value):
        raise CalculatorError("result is too large")
    if isinstance(value, int) and value.bit_length() > MAX_BITS:
        raise CalculatorError("result is too large")
    return value


def _evaluate(node):
    match node:
        case ast.Constant(value=int() | float() as value) if not isinstance(value, bool):
            return _check(value)
        case ast.BinOp(left=left, op=op, right=right) if type(op) in _BINARY:
            a, b = _evaluate(left), _evaluate(right)
            if isinstance(op, ast.Pow) and isinstance(a, int) and isinstance(b, int):
                if abs(a).bit_length() * b > MAX_BITS:
                    raise CalculatorError("result is too large")
            return _check(_BINARY[type(op)](a, b))
        case ast.UnaryOp(op=op, operand=operand) if type(op) in _UNARY:
            return _UNARY[type(op)](_evaluate(operand))
        case ast.Call(func=ast.Name(id=name), args=[arg], keywords=[]) if name in _FUNCTIONS:
            return _check(_FUNCTIONS[name](_evaluate(arg)))
        case _:
            raise CalculatorError("unsupported expression")


def calculate(expression: str) -> str:
    """Safely evaluate a math expression without using eval()."""
    text = _normalize(expression)
    if len(text) > MAX_LENGTH:
        raise CalculatorError("expression is too long")
    try:
        result = _evaluate(ast.parse(text, mode="eval").body)
    except CalculatorError:
        raise
    except (SyntaxError, ValueError, ArithmeticError, RecursionError) as error:
        raise CalculatorError(f"cannot calculate: {error}") from error

    if isinstance(result, float):
        if result.is_integer() and abs(result) < 1e15:
            return str(int(result))
        return f"{result:.12g}"
    return str(result)