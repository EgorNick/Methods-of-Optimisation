
import matplotlib.pyplot as plt

from optimization import optimize
from visualization import plot_optimization
from function_parser import parse_function


def print_result(number, expression, result):
    print(f"\nРЕЗУЛЬТАТЫ ТЕСТА {number}")
    print("=" * 40)
    print(f"Функция: {expression}")
    print(f"Аргумент минимума: {result['x_min']:.6f}")
    print(f"Минимум функции: {result['f_min']:.6f}")
    print(f"Количество итераций: {result['iterations']}")
    print(f"Время выполнения: {result['time']:.6f} сек.")
    print(f"Нижняя оценка: {result['lower_bound']:.6f}")
    print(f"Оценка погрешности: {result['error']:.6f}")

    if result["converged"]:
        print("Точность достигнута: да")
    else:
        print("Точность достигнута: нет")

    print(f"Причина остановки: {result['stop_reason']}")

def run_tests():
    tests = [
        {
            "expression": "x**2 + 2*sin(5*x)",
            "a": -2,
            "b": 2,
            "eps": 0.01,
            "L": 14
        },
        {
            "expression": "10 + x**2 - 10*cos(2*pi*x)",
            "a": -5.12,
            "b": 5.12,
            "eps": 0.01,
            "L": 74
        }
    ]

    for i, test in enumerate(tests):
        func = parse_function(test["expression"])

        result = optimize(
            func,
            test["a"],
            test["b"],
            test["eps"],
            test["L"]
        )

        print_result(i + 1, test["expression"], result)

        fig = plot_optimization(
        func,
        test["a"],
        test["b"],
        test["L"],
        result,
        f"Тест {i + 1}: {test['expression']}"
        )

        fig.canvas.manager.set_window_title(f"Тест {i + 1}")
        plt.show(block=True)


def run_custom():
    print("\nРЕШЕНИЕ СОБСТВЕННОЙ ЗАДАЧИ")
    print("=" * 40)

    expression = input(
        "Введите функцию f(x): "
    )

    a = float(input("Введите левую границу интервала a: "))
    b = float(input("Введите правую границу интервала b: "))
    eps = float(input("Введите точность epsilon: "))
    L = float(input("Введите константу Липшица L: "))

    func = parse_function(expression)

    result = optimize(func, a, b, eps, L)

    print_result(1, expression, result)

    plot_optimization(func, a, b, L, result, f"Исходная функция: {expression}")
    plt.show()


def main():
    print("МЕТОД ЛОМАНЫХ — МЕТОД ПИЯВСКОГО")
    print("=" * 40)
    print("1. Запустить готовые тесты")
    print("2. Решить задачу со своей функцией")

    choice = input("\nВыберите режим (1 или 2): ")

    try:
        if choice == "1":
            run_tests()

        elif choice == "2":
            run_custom()

        else:
            print("Ошибка: выберите 1 или 2.")

    except (ValueError, TypeError, SyntaxError) as error:
        print(f"\nОшибка: {error}")


if __name__ == "__main__":
    main()
