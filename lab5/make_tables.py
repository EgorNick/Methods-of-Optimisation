import csv

ALGOS = [
    ("Simulated Annealing", "### 5.3. Результаты Simulated Annealing"),
    ("Tabu Search", "### 5.4. Результаты Tabu Search"),
    ("Hybrid SA + Tabu", "### 5.5. Результаты Hybrid SA + Tabu"),
]

with open("results/experiment_results.csv", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

for algo, title in ALGOS:
    print(f"\n{title}\n")
    print("| № | Seed | x₁ | x₂ | f(x_best) | ε = \\|f(x_best)\\| | Время, с | NFE |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        if r["algorithm"] != algo:
            continue
        f_val = float(r["f"])
        print(
            f"| {r['run']} | {r['seed']} "
            f"| {float(r['x1']):.4f} | {float(r['x2']):.4f} "
            f"| {f_val:.6f} | {f_val:.6f} "
            f"| {float(r['time']):.3f} | {r['nfe']} |"
        )