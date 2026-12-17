"""Tests for reading CMS event data."""

import pytest

from boson.data_loader import load_events


HEADER = (
    "E1,px1,py1,pz1,Q1,"
    "E2,px2,py2,pz2,Q2,M\n"
)


def test_load_valid_event(tmp_path):
    """A correctly formatted CSV row must produce one event."""

    file_path = tmp_path / "events.csv"

    # Temporary test data make the test independent of CERN downloads.
    file_path.write_text(
        HEADER
        + "50,50,0,0,1,50,-50,0,0,-1,100\n",
        encoding="utf-8",
    )

    events = load_events(file_path)

    assert len(events) == 1
    assert events[0].first.energy == 50.0
    assert events[0].second.charge == -1
    assert events[0].reference_mass == 100.0


def test_missing_column_is_rejected(tmp_path):
    """A changed CSV schema must produce a clear error."""

    file_path = tmp_path / "invalid.csv"

    file_path.write_text(
        "E1,px1\n50,20\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="missing required columns"):
        load_events(file_path)


def test_invalid_number_is_rejected(tmp_path):
    """Corrupt measurements must not silently enter the analysis."""

    file_path = tmp_path / "invalid.csv"

    file_path.write_text(
        HEADER
        + "invalid,50,0,0,1,50,-50,0,0,-1,100\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="line 2"):
        load_events(file_path)