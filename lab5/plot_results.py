import csv
import numpy as np
import matplotlib.pyplot as plt


def load_results():
    data = {}

    with open(
        "results/experiment_results.csv",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["algorithm"]
            data.setdefault(name, []).append(float(row["f"]))

    return data

def create_boxplot(data):
    names = list(data.keys())
    values = [data[name] for name in names]

    plt.figure(figsize=(10, 6))

    plt.boxplot(
        values,
        tick_labels=names,
        showmeans=True
    )

    plt.yscale("log")
    plt.ylabel("Значение целевой функции (лог. шкала)")
    plt.title("Сравнение алгоритмов: Boxplot")
    plt.grid(axis="y", alpha=0.3, which="both")
    plt.tight_layout()

    plt.savefig("img/boxplot.png", dpi=300)
    plt.close()
    
def main():
    data = load_results()
    create_boxplot(data)

    print("График сохранён: img/boxplot.png")


if __name__ == "__main__":
    main()