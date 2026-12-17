"""Plot reconstructed dimuon invariant-mass distributions."""

from pathlib import Path

import matplotlib

# A non-interactive backend allows plots to be generated reliably
# from terminal sessions and automated test environments.
matplotlib.use("Agg")

import matplotlib.pyplot as plt  # pylint: disable=wrong-import-position
import numpy as np


def plot_mass_distribution(
    masses: list[float],
    output_path: Path,
) -> None:
    """Save a histogram of reconstructed invariant masses."""

    if not masses:
        raise ValueError("Cannot plot an empty mass distribution")

    # Creating the output directory here allows the plotting component
    # to be used independently of the command-line application.
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Fixed bin edges make plots comparable between different runs.
    bins = np.linspace(60.0, 110.0, 101)

    figure, axis = plt.subplots(figsize=(10, 6))

    axis.hist(
        masses,
        bins=bins,
        color="steelblue",
        edgecolor="black",
        linewidth=0.3,
    )

    # This reference line marks the approximate established Z mass.
    # It is not a fitted result from the present dataset.
    axis.axvline(
        91.19,
        color="red",
        linestyle="--",
        label="Reference Z mass: 91.19 GeV",
    )

    axis.set_xlabel("Dimuon invariant mass (GeV/c²)")
    axis.set_ylabel("Number of events per 0.5 GeV bin")
    axis.set_title("CMS dimuon invariant-mass distribution")

    axis.legend()
    axis.grid(alpha=0.3)

    figure.tight_layout()
    figure.savefig(output_path, dpi=200)

    # Closing the figure prevents unnecessary memory accumulation
    # when the function is called repeatedly.
    plt.close(figure)