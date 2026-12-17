"""Optional integration test against the downloaded CMS dataset."""

from pathlib import Path

import numpy as np
import pytest

from boson.analysis import reconstruct_events
from boson.data_loader import load_events


DATA_PATH = Path("data/raw/dimuon100k.csv")


@pytest.mark.skipif(
    not DATA_PATH.exists(),
    reason="CERN dataset has not been downloaded",
)
def test_reconstruction_agrees_with_cern_reference():
    """Reconstructed masses should agree within CSV rounding precision."""

    events = load_events(DATA_PATH)

    result = reconstruct_events(events)

    calculated = np.asarray(result.masses)
    reference = np.asarray(result.reference_masses)

    differences = np.abs(calculated - reference)

    # The tolerance is an initial acceptance criterion for the
    # rounded educational data, not an experimental uncertainty.
    assert np.quantile(differences, 0.99) < 0.01