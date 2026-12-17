"""Read and validate CMS dimuon event records."""

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Muon:
    """Represent the measured quantities needed for reconstruction."""

    energy: float
    px: float
    py: float
    pz: float
    charge: int


@dataclass(frozen=True)
class DimuonEvent:
    """Represent the two muons and CERN's reference mass."""

    first: Muon
    second: Muon
    reference_mass: float


def load_events(file_path: Path) -> list[DimuonEvent]:
    """Load CMS events, rejecting malformed or incomplete records."""

    events = []

    # The standard-library CSV reader avoids adding a large dependency
    # for a dataset that can comfortably be processed in memory.
    with file_path.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as csv_file:

        reader = csv.DictReader(csv_file)

        # Explicitly checking the schema makes format changes visible
        # instead of allowing them to cause obscure errors later.
        required_columns = {
            "E1", "px1", "py1", "pz1", "Q1",
            "E2", "px2", "py2", "pz2", "Q2",
            "M",
        }

        if not required_columns.issubset(set(reader.fieldnames or [])):
            raise ValueError("CSV file is missing required columns")

        for row_number, row in enumerate(reader, start=2):
            try:
                first = Muon(
                    energy=float(row["E1"]),
                    px=float(row["px1"]),
                    py=float(row["py1"]),
                    pz=float(row["pz1"]),
                    charge=int(row["Q1"]),
                )

                second = Muon(
                    energy=float(row["E2"]),
                    px=float(row["px2"]),
                    py=float(row["py2"]),
                    pz=float(row["pz2"]),
                    charge=int(row["Q2"]),
                )

                reference_mass = float(row["M"])

            except (ValueError, TypeError, KeyError) as error:
                raise ValueError(
                    f"Invalid event data on CSV line {row_number}"
                ) from error

            events.append(
                DimuonEvent(
                    first=first,
                    second=second,
                    reference_mass=reference_mass,
                )
            )

    return events