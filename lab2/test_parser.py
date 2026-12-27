from function_parser import parse_function

# Функция задаётся обычной строкой
expression = "x**2 + 2*sin(5*x)"

# Преобразуем строку в функцию Python
f = parse_function(expression)

# Проверяем вычисления
print("Функция:", expression)
print("f(0):", f(0))
print("f(1):", f(1))