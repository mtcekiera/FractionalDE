import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from scipy.special import gamma


# ============================================================
# Configuration
# ============================================================

DATA_DIR = Path("./data/P1_ML_extra")
PLOTS_DIR = Path("./plots/P1_ML_extra")
PLOTS_DIR.mkdir(parents=True, exist_ok=True)

ALPHAS = {
    "ML3": 0.3,
    "ML5": 0.5,
    "ML8": 0.8
}

COLORS = {
    "ML3": "C0",
    "ML5": "C1",
    "ML8": "C2"
}

# "t"       -> E_alpha(-t)
# "t_alpha" -> E_alpha(-t^alpha)
ARGUMENT = "t"

# Show asymptotic approximations only for t >= this value
ASYMPTOTIC_START = 1.0



def plot_mittag_leffler(
    filename,
    output=None,
    argument="t",
    asymptotic_start=10.0
):

    df = pd.read_csv(filename)

    t = df["t"].to_numpy(dtype=float)

    fig, ax = plt.subplots(figsize=(9, 6))

    for column, alpha in ALPHAS.items():

        y = df[column].to_numpy(dtype=float)
        color = COLORS[column]

        valid = (
            np.isfinite(t)
            & np.isfinite(y)
            & (t > 0)
            & (y > 0)
        )

        t_valid = t[valid]
        y_valid = y[valid]

        if len(t_valid) == 0:
            continue


        ax.loglog(
            t_valid,
            y_valid,
            color=color,
            linewidth=1.8,
            label=rf"$E_{{{alpha}}}$"
        )


        t_asym = t_valid[t_valid >= asymptotic_start]

        if len(t_asym) == 0:
            continue

        if argument == "t":

            # E_alpha(-t) ~ 1 / [t Gamma(1-alpha)]
            asymptotic = (
                1.0 / (t_asym * gamma(1.0 - alpha))
            )

        elif argument == "t_alpha":

            # E_alpha(-t^alpha) ~ t^-alpha / Gamma(1-alpha)
            asymptotic = (
                t_asym**(-alpha) / gamma(1.0 - alpha)
            )

        else:
            raise ValueError("argument must be 't' or 't_alpha'")

        ax.loglog(
            t_asym,
            asymptotic,
            color=color,
            linestyle="--",
            linewidth=1.5,
            label=rf"Asymptotic $\alpha={alpha}$"
        )


    ax.set_xlabel(r"$t$")
    ax.set_ylabel(r"$E_\alpha$")
    ax.set_title("Mittag-Leffler functions and asymptotic behaviour")

    ax.grid(
        True,
        which="major",
        linestyle="-",
        alpha=0.3
    )

    ax.grid(
        True,
        which="minor",
        linestyle=":",
        alpha=0.15
    )

    ax.legend()

    fig.tight_layout()

    if output is not None:
        output = Path(output)
        output.parent.mkdir(parents=True, exist_ok=True)

        fig.savefig(
            output,
            dpi=300,
            bbox_inches="tight"
        )

    plt.close(fig)

def plot_asymptotic_error(
    filename,
    output=None,
    argument="t",
    error_type="relative",
    asymptotic_start=10.0
):

    df = pd.read_csv(filename)

    t = df["t"].to_numpy(dtype=float)

    fig, ax = plt.subplots(figsize=(9, 6))

    for column, alpha in ALPHAS.items():

        y = df[column].to_numpy(dtype=float)
        color = COLORS[column]

        valid = (
            np.isfinite(t)
            & np.isfinite(y)
            & (t >= asymptotic_start)
            & (t > 0)
        )

        t_valid = t[valid]
        y_valid = y[valid]

        if len(t_valid) == 0:
            continue

        # Theoretical asymptotic approximation
        if argument == "t":
            asymptotic = (
                1.0 / (t_valid * gamma(1.0 - alpha))
            )

        elif argument == "t_alpha":
            asymptotic = (
                t_valid**(-alpha) / gamma(1.0 - alpha)
            )

        else:
            raise ValueError(
                "argument must be 't' or 't_alpha'"
            )

        # Absolute error
        error = np.abs(y_valid - asymptotic)

        # Relative error
        if error_type == "relative":
            with np.errstate(divide="ignore", invalid="ignore"):
                error = error / np.abs(y_valid)

        elif error_type != "absolute":
            raise ValueError(
                "error_type must be 'absolute' or 'relative'"
            )

        valid_error = np.isfinite(error) & (error > 0)

        ax.loglog(
            t_valid[valid_error],
            error[valid_error],
            color=color,
            linewidth=1.8,
            label=rf"$\alpha={alpha}$"
        )

    ax.set_xlabel(r"$t$")

    if error_type == "relative":
        ax.set_ylabel("Relative asymptotic error")
        ax.set_title("Relative error of the asymptotic approximation")
    else:
        ax.set_ylabel("Absolute asymptotic error")
        ax.set_title("Absolute error of the asymptotic approximation")

    ax.grid(True, which="major", alpha=0.3)
    ax.grid(True, which="minor", linestyle=":", alpha=0.15)

    ax.legend()
    fig.tight_layout()

    if output is not None:
        output = Path(output)
        output.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output, dpi=300, bbox_inches="tight")

    plt.close(fig)


if __name__ == "__main__":

    plot_mittag_leffler(
        filename = DATA_DIR / "P1_ML_extra.csv",
        output= PLOTS_DIR / "P1_ML_extra.png",
        argument=ARGUMENT,
        asymptotic_start=ASYMPTOTIC_START
    )
    plot_asymptotic_error(
        filename = DATA_DIR / "P1_ML_extra.csv",
        output= PLOTS_DIR / "P1_ML_extra_error.png",
        argument=ARGUMENT,
        asymptotic_start=ASYMPTOTIC_START
    )