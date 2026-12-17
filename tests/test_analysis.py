"""Tests for dimuon event selection and reconstruction."""

import pytest

from boson.analysis import reconstruct_events
from boson.data_loader import DimuonEvent, Muon


def make_event(charge1, charge2):
    """Create a controlled event for testing selection behaviour."""

    first = Muon(
        energy=50.0,
        px=50.0,
        py=0.0,
        pz=0.0,
        charge=charge1,
    )

    second = Muon(
        energy=50.0,
        px=-50.0,
        py=0.0,
        pz=0.0,
        charge=charge2,
    )

    return DimuonEvent(
        first=first,
        second=second,
        reference_mass=100.0,
    )


def test_opposite_charge_event_is_selected():
    """An opposite-charge pair should enter the reconstruction."""

    result = reconstruct_events([make_event(1, -1)])

    assert result.selected_events == 1
    assert result.masses[0] == pytest.approx(100.0)


def test_same_charge_event_is_rejected():
    """Same-charge pairs must not enter this decay-channel sample."""

    result = reconstruct_events([make_event(1, 1)])

    assert result.selected_events == 0
    assert result.masses == []


def test_empty_dataset():
    """An empty input should produce an empty valid result."""

    result = reconstruct_events([])

    assert result.total_events == 0
    assert result.selected_events == 0
    assert result.masses == []