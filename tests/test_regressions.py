"""Regression tests for the NaN-check bug fixed in commit 6107925.

The report used to test for a missing average with row["x"] == row["x"],
which only works for a float NaN. A None or pd.NA (what pandas produces for
a missing value in a nullable column) raised a TypeError instead of
printing "n/a". The None and pd.NA cases were confirmed to fail with the
fix temporarily reverted (the float NaN case passes either way and is kept
as a baseline).
"""

from __future__ import annotations

import pandas as pd
import pytest

from risk_tracker import TREND_COLORS, _fmt_avg, _trend_basis


@pytest.mark.parametrize("missing", [float("nan"), None, pd.NA])
def test_missing_average_prints_n_a(missing):
    assert _fmt_avg(missing) == "n/a"


def test_real_average_prints_one_decimal():
    assert _fmt_avg(12.345) == "12.3"


# --- 1.3.0 -------------------------------------------------------------------

def test_every_trend_has_its_own_color():
    """A risk that dropped off the register was drawn in the same amber as a stable one."""
    assert len(set(TREND_COLORS.values())) == len(TREND_COLORS)


def test_report_says_when_the_trend_score_is_only_a_placeholder():
    assert _trend_basis({"trend_assessable": True, "trend_score": 35.0}) == "basis for the trend score above"
    assert "too few to score a trend" in _trend_basis({"trend_assessable": False, "trend_score": 25.0})
