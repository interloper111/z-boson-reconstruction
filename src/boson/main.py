"""Command-line application for CMS dimuon reconstruction."""

import argparse
from pathlib import Path

import numpy as np

from boson.analysis import reconstruct_events
from boson.data_loader import load_events
from boson.plotting import plot_mass_distribution


def main() -> None:
    """Load events, reconstruct masses and save the distribution."""

    parser = argparse.ArgumentParser(
        description="Reconstruct dimuon invariant masses from CMS data."
    )

    # Command-line arguments let users change input and output files
    # without modifying the application's source code.
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/raw/dimuon100k.csv"),
        help="Path to the CMS CSV dataset",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/z_mass_histogram.png"),
        help="Path for the generated histogram",
    )

    args = parser.parse_args()

    print("Loading CMS collision data...")

    events = load_events(args.input)

    print(f"Loaded {len(events)} events")

    print("Reconstructing invariant masses...")

    result = reconstruct_events(events)

    print(f"Selected {result.selected_events} opposite-charge events")

    if not result.masses:
        raise ValueError("No opposite-charge events were selected")

    # CERN's mass column is used only as an independent comparison.
    differences = np.asarray(result.masses) - np.asarray(
        result.reference_masses
    )

    maximum_difference = float(np.max(np.abs(differences)))

    print(
        "Maximum absolute difference from supplied masses: "
        f"{maximum_difference:.6f} GeV"
    )

    plot_mass_distribution(
        result.masses,
        args.output,
    )

    print(f"Histogram saved to {args.output}")


if __name__ == "__main__":
    main()