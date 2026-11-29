import numpy as np
import matplotlib.pyplot as plt
import scipy.special as spc
import pandas as pd
from pathlib import Path


def plot_relation(
    x, numerical, analytical, filename, *,
    num_label="Numerical",
    ana_label="Analytical",
    xlabel="x",
    ylabel="f(x)",
    title=None
):

    x = np.asarray(x)
    numerical = np.asarray(numerical)

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.scatter(
        x, numerical,
        marker="o",
        s=10,
        color="C0",
        label=num_label,
        zorder=3
    )


    ax.plot(
        t, analytical,
        linestyle="-",
        linewidth=3.0,
        color="C1",
        label=ana_label
    )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    if title is not None:
        ax.set_title(title)

    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()

    fig.savefig(filename, dpi=300)
    plt.close(fig)


def plot_solution(
    x, analytical, filename, *,
    xlabel="x",
    ylabel="f(x)",
    title=None
):

    x = np.asarray(x)
    fig, ax = plt.subplots(figsize=(9, 6))

    ax.plot(
        t, analytical,
        linestyle="-",
        linewidth=3.0,
        color="C1",
    )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    if title is not None:
        ax.set_title(title)

    ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()

    fig.savefig(filename, dpi=300)
    plt.close(fig)

if __name__ == "__main__":

    DATA_DIR = Path("data/P21")
    PLOTS_DIR = Path("plots/P21")

    PLOTS_DIR.mkdir(parents=True, exist_ok=True)

    solution_data = pd.read_csv(DATA_DIR / "solution.csv")
    l1_data = pd.read_csv(DATA_DIR / "l1.csv")
    gl_data = pd.read_csv(DATA_DIR / "gl.csv")
    abm_data = pd.read_csv(DATA_DIR / "abm.csv")
    pt_data = pd.read_csv(DATA_DIR / "pt.csv")

    t = solution_data["t"].to_numpy()
    solution = solution_data["y"].to_numpy()
    l1 = l1_data["y"].to_numpy()
    gl = gl_data["y"].to_numpy()
    abm = abm_data["y"].to_numpy()
    pt = pt_data["y"].to_numpy()


    plot_relation(
        t,
        l1,
        solution,
        PLOTS_DIR / "l1.png",
        num_label=r"Numeric",
        ana_label=r"Exact",
        xlabel=r"$t$",
        ylabel=r"$y$",
        title=r"L1 solution ($\alpha=1$)"
    )

    plot_relation(
        t,
        gl,
        solution,
        PLOTS_DIR / "gl.png",
        num_label=r"Numeric",
        ana_label=r"Exact",
        xlabel=r"$t$",
        ylabel=r"$y$",
        title=r"GL solution ($\alpha=1$)"
    )

    plot_relation(
        t,
        abm,
        solution,
        PLOTS_DIR / "abm.png",
        num_label=r"Numeric",
        ana_label=r"Exact",
        xlabel=r"$t$",
        ylabel=r"$y$",
        title=r"ABM solution ($\alpha=1$)"
    )

    plot_relation(
        t,
        pt,
        solution,
        PLOTS_DIR / "pt.png",
        num_label=r"Numeric",
        ana_label=r"Exact",
        xlabel=r"$t$",
        ylabel=r"$y$",
        title=r"PT solution ($\alpha=1$)"
    )

    plot_solution(t, solution, PLOTS_DIR / "solution_a05.png",
                  xlabel=r"$t$",
                  ylabel=r"$y$",
                  title=r"Exact solution, $\alpha=0.5$")