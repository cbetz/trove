"""Dictionary variables against CMS's Hospital Provider Cost Report file, on real data.

Skipped unless both FY2023 files are present locally; CI won't have them. Run
`uv run python scripts/validate_hcris_against_puf.py 2023` once to download them.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from hcris import parse_zip, pivot_wide
from hcris.puf import PUF_COLUMNS, compare_to_puf, read_puf

FY2023_ZIP = Path("data/raw/hcris/HOSP10FY2023.zip")
FY2023_PUF = Path("data/raw/cms_puf/CostReport_2023_Final.csv")

pytestmark = pytest.mark.skipif(
    not (FY2023_ZIP.exists() and FY2023_PUF.exists()),
    reason=f"{FY2023_ZIP} or {FY2023_PUF} not present; run validate_hcris_against_puf.py first",
)


@pytest.fixture(scope="module")
def comparison():
    return compare_to_puf(pivot_wide(parse_zip(FY2023_ZIP)), read_puf(FY2023_PUF))


def test_fy2023_every_mapped_variable_agrees_with_cms(comparison) -> None:
    """Holds across refreshes: on the reports both files share, values are the same."""
    assert comparison.matched > 4000
    assert comparison.differences.empty, comparison.differences.head(20).to_string()
    assert (comparison.summary["equal"] > 0).all()
    assert len(comparison.summary) == len(PUF_COLUMNS)


def test_fy2023_report_overlap(comparison) -> None:
    """Pinned to the files CMS published 2026-10-05 (downloaded 2026-12-02). Each holds
    6,109 reports, but CMS's file has earlier versions of 963 of them under other record
    numbers. Bump these when the files are refreshed."""
    assert comparison.matched == 5146
    assert comparison.only_hcris == 963
    assert comparison.only_puf == 963
