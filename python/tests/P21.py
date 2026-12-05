import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path


def plot_solutions(data, filename, N):

    t = data["t"].to_numpy()
    dt = t[1] - t[0]

    fig, ax = plt.subplots(figsize=(9, 6))

    methods = [
        ("gl",  "GL",  "C0", "o"),
        ("l1",  "L1",  "C1", "s"),
        ("abm", "ABM", "C2", "^"),
        ("pt",  "PT",  "C3", "D")
    ]

    ax.plot(
        t, data["analytic"],
        color="black",
        linewidth=2.0,
        label="Exact",
        zorder=2
    )

    for column, label, color, marker in methods:

        ax.scatter(
            t, data[column],
            marker=marker,
            s=20,
            facecolors="none",
            edgecolors=color,
            label=label,
            zorder=3
        )

    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$y(t)$")
    ax.set_title(rf"$N={N}, \quad \Delta t={dt:.5f}$")

    ax.grid(True, alpha=0.3)
    ax.legend()

    fig.tight_layout()
    fig.savefig(filename, dpi=300)
    plt.close(fig)


if __name__ == "__main__":

    DATA_DIR = Path("data/P21")
    PLOTS_DIR = Path("plots/P21")

    PLOTS_DIR.mkdir(parents=True, exist_ok=True)

    for file in sorted(DATA_DIR.glob("N_*.csv")):

        N = int(file.stem.split("_")[1])
        data = pd.read_csv(file)

        plot_solutions(
            data,
            PLOTS_DIR / f"N_{N}.png",
            N
        )