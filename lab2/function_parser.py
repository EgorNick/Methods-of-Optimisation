import sympy as sp
import numpy as np

def parse_function(expression):
    """
    Преобразование математической строки в функцию Python.
    """

    x = sp.Symbol("x")

    allowed_functions = {
        "sin": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
        "exp": sp.exp,
        "log": sp.log,
        "sqrt": sp.sqrt,
        "abs": sp.Abs,
        "pi": sp.pi,
        "e": sp.E
    }

    try:
        # Разбираем математическое выражение
        symbolic_function = sp.sympify(
            expression,
            locals={"x": x, **allowed_functions}
        )

        # Проверяем, что выражение зависит только от x
        if not symbolic_function.free_symbols.issubset({x}):
            raise ValueError("Допускается только переменная x.")

        # Преобразуем выражение в функцию Python
        numerical_function = sp.lambdify(
            x,
            symbolic_function,
            modules=["numpy"]
        )

        return numerical_function

    except Exception as error:
        raise ValueError(
            f"Не удалось разобрать функцию: {error}"
        )