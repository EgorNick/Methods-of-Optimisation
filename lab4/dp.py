from typing import List, Tuple
import math

class ResourceDP:
    def __init__(self, R: int, values: List[List[int]],
                 domains: List[List[int]], maximize: bool = True):
        self.R = R
        self.values = values          # values[i][x] — полезность i-ой теплицы
        self.domains = domains        # domains[i] — допустимые x для i-ой теплицы
        self.maximize = maximize
        self.INF = -math.inf if maximize else math.inf

    def _is_better(self, a: float, b: float):
        return a > b if self.maximize else a < b

    def _is_equal(self, a: float, b: float):
        return a == b

    def solve(self):
        n, R = len(self.values), self.R
        # F[k][s] — лучшее значение для первых k каналов при s ресурсах
        F    = [[self.INF] * (R + 1) for _ in range(n + 1)]
        # args[k][s] — СПИСОК всех x, при которых достигается F[k][s]
        args = [[[] for _ in range(R + 1)] for _ in range(n + 1)]
        F[0][0] = 0

        for k in range(1, n + 1):
            for s in range(R + 1):
                for x in self.domains[k - 1]:
                    if x > s:
                        break
                    prev = F[k - 1][s - x]
                    if prev == self.INF:
                        continue
                    val = self.values[k - 1][x] + prev

                    if F[k][s] == self.INF or self._is_better(val, F[k][s]):
                        # нашли строго лучший вариант — начинаем список заново
                        F[k][s] = val
                        args[k][s] = [x]
                    elif self._is_equal(val, F[k][s]):
                        # такой же максимум — добавляем альтернативу в список
                        if x not in args[k][s]:
                            args[k][s].append(x)

        if F[n][R] == self.INF:
            return self.INF, []

        solutions: List[List[int]] = []

        def backtrack(k: int, s: int, acc: List[int]):
            if k == 0:
                solutions.append(list(reversed(acc)))
                return
            for x in args[k][s]:
                backtrack(k - 1, s - x, acc + [x])

        backtrack(n, R, [])
        return F[n][R], solutions


if __name__ == "__main__":
    R = 9
    values = [
        [0, 3, 7, 11, 14, 16, 17, 18, 19, 20],   # томаты
        [0, 4, 9, 12, 14, 15, 16, 17, 18, 19],   # огурцы
        [0, 2, 6, 10, 15, 19, 22, 24, 26, 28],   # перец
    ]
    domains = [
        list(range(1, R + 1)),   # томаты ≥ 1
        list(range(1, R + 1)),   # огурцы ≥ 1
        [1, 2, 3],               # перец: 1..3
    ]

    dp = ResourceDP(R, values, domains, maximize=True)
    best, plans = dp.solve()

    print("Оптимальное значение:", best)
    for i, plan in enumerate(plans, 1):
        tomatoes, cucumbers, pepper = plan
        check = values[0][tomatoes] + values[1][cucumbers] + values[2][pepper]
        print(f"  Способ {i}: {tomatoes}, {cucumbers}, {pepper}: "
              f" {check}")