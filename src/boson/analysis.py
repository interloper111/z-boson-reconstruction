"""Event selection and invariant-mass reconstruction."""

from dataclasses import dataclass

from boson.data_loader import DimuonEvent
from boson.physics import invariant_mass


@dataclass(frozen=True)
class AnalysisResult:
    """Store the calculated masses and their reference values."""

    masses: list[float]
    reference_masses: list[float]
    total_events: int
    selected_events: int


def reconstruct_events(
    events: list[DimuonEvent],
) -> AnalysisResult:
    """Reconstruct masses for opposite-charge dimuon events."""

    masses = []
    reference_masses = []

    for event in events:

        # Opposite charges are required for the decay channel
        # Z -> mu+ mu-, so same-charge pairs are excluded.
        if event.first.charge * event.second.charge != -1:
            continue

        # Reconstruct independently rather than copying CERN's
        # supplied invariant-mass column.
        mass = invariant_mass(
            event.first.energy,
            event.first.px,
            event.first.py,
            event.first.pz,
            event.second.energy,
            event.second.px,
            event.second.py,
            event.second.pz,
        )

        masses.append(mass)
        reference_masses.append(event.reference_mass)

    return AnalysisResult(
        masses=masses,
        reference_masses=reference_masses,
        total_events=len(events),
        selected_events=len(masses),
    )