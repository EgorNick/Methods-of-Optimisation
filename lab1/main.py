from scipy.optimize import linprog

# Коэффициенты целевой функции:
# Z = 2*x1 + x2 + x3 + 3*x4
c = [2, 1, 1, 3]

# Ограничение:
# x1 + 2*x2 + x4 <= 10
A_ub = [
    [1, 2, 0, 1],
]
b_ub = [10]

# Ограничения равенства:
# x1 + x3 + x4 = 7
A_eq = [
    [1, 0, 1, 1],
]
b_eq = [7]

# Ограничение:
# x2 + 2*x3 >= 5
# Преобразуем в -x2 - 2*x3 <= -5
A_ub.append([0, -1, -2, 0])
b_ub.append(-5)

# Неотрицательность переменных
bounds = [(0, None)] * 4

result = linprog(
    c,
    A_ub=A_ub,
    b_ub=b_ub,
    A_eq=A_eq,
    b_eq=b_eq,
    bounds=bounds,
    method="highs"
)

if result.success:
    print("Оптимальное решение:")
    for i, value in enumerate(result.x, start=1):
        print(f"x{i} = {value:.2f}")

    print(f"\nМинимальное значение Z = {result.fun:.2f}")
else:
    print("Решение не найдено:", result.message)