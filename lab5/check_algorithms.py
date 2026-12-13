from functions import levy_n13, LEVY_BOUNDS
from simulated_annealing import simulated_annealing
from tabu_search import tabu_search


algorithms = [
    ("SA", simulated_annealing),
    ("Tabu", tabu_search)
]

for name, algorithm in algorithms:
    result = algorithm(
        levy_n13,
        LEVY_BOUNDS,
        seed=42
    )

    print(f"\n{name}")
    print("f:", result["f"])
    print("NFE:", result["nfe"])
    print("history:", len(result["history"]))
    print("snapshots:", result["snapshots"].shape)

    assert result["nfe"] == 10000
    assert len(result["history"]) == 10000
    assert result["snapshots"].shape == (10000, 2)

print("\nВсе проверки пройдены!")