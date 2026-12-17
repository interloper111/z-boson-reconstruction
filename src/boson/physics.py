"""Relativistic calculations used in dimuon reconstruction."""

import math

def invariant_mass(
    energy1: float,
    px1: float,
    py1: float,
    pz1: float,
    energy2: float,
    px2: float,
    py2: float,
    pz2: float,
) -> float:
    """Return the invariant mass of two particles in natural units.

    Energies and momenta are supplied in GeV and natural-unit
    momentum units respectively. The returned mass is in GeV.

    A small negative mass-squared value can arise from floating-point
    rounding. Larger negative values indicate invalid input data.
    """

    # Combining four-momenta is required because the invariant mass
    # belongs to the two-particle system, not either particle alone.
    total_energy = energy1 + energy2

    total_px = px1 + px2
    total_py = py1 + py2
    total_pz = pz1 + pz2

    # The Minkowski metric determines the relative signs of the
    # energy and spatial momentum terms.
    mass_squared = (
        total_energy**2
        - total_px**2
        - total_py**2
        - total_pz**2
    )

    # Reject non-finite measurements before attempting a square root.
    if not math.isfinite(mass_squared):
        raise ValueError("Invariant mass squared must be finite")

    # Floating-point cancellation can produce tiny negative values
    # for systems whose true invariant mass is close to zero.
    scale = max(
        total_energy**2,
        total_px**2 + total_py**2 + total_pz**2,
        1.0,
    )

    tolerance = 1e-12 * scale

    if mass_squared < -tolerance:
        raise ValueError("Unphysical negative invariant mass squared")

    return math.sqrt(max(mass_squared, 0.0))