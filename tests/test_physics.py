"""Tests for relativistic invariant-mass calculations."""

import math

import pytest

from boson.physics import invariant_mass


def test_two_particles_at_rest():
    """The mass of a stationary system equals its total energy."""

    # Two stationary particles have zero spatial momentum.
    # Their combined invariant mass must therefore equal E1 + E2.
    result = invariant_mass(
        5.0, 0.0, 0.0, 0.0,
        3.0, 0.0, 0.0, 0.0,
    )

    assert result == pytest.approx(8.0)


def test_back_to_back_massless_particles():
    """Equal and opposite momenta produce a stationary pair."""

    # Each particle is massless and has E = |p|.
    # Their momenta cancel, leaving total energy of 100 GeV.
    result = invariant_mass(
        50.0, 50.0, 0.0, 0.0,
        50.0, -50.0, 0.0, 0.0,
    )

    assert result == pytest.approx(100.0)


def test_invariant_mass_under_lorentz_boost():
    """A common Lorentz boost must preserve invariant mass."""

    beta = 0.6
    gamma = 1.0 / math.sqrt(1.0 - beta**2)

    # Start with two massless particles travelling in opposite
    # directions, then boost both four-vectors along the x-axis.
    energy1 = gamma * (50.0 - beta * 50.0)
    px1 = gamma * (50.0 - beta * 50.0)

    energy2 = gamma * (50.0 + beta * 50.0)
    px2 = gamma * (-50.0 - beta * 50.0)

    result = invariant_mass(
        energy1, px1, 0.0, 0.0,
        energy2, px2, 0.0, 0.0,
    )

    assert result == pytest.approx(100.0)


def test_unphysical_four_momentum_is_rejected():
    """A substantially spacelike total momentum must be rejected."""

    with pytest.raises(ValueError):
        invariant_mass(
            1.0, 10.0, 0.0, 0.0,
            1.0, 0.0, 0.0, 0.0,
        )


def test_non_finite_input_is_rejected():
    """Non-finite measurements must not produce a reported mass."""

    with pytest.raises(ValueError):
        invariant_mass(
            math.nan, 0.0, 0.0, 0.0,
            5.0, 0.0, 0.0, 0.0,
        )