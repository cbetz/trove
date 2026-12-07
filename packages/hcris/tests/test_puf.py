"""compare_to_puf on small hand-built frames, plus the catalog lookup."""

from __future__ import annotations

import pandas as pd
import pytest
from hcris import load_dictionary
from hcris.puf import PUF_COLUMNS, _puf_url_from_catalog, compare_to_puf

COLUMNS = {"total_beds": "Number of Beds", "hospital_name": "Hospital Name"}


def _wide(rows: list[tuple]) -> pd.DataFrame:
    wide = pd.DataFrame(
        rows, columns=["rpt_rec_num", "prvdr_num", "fy_end_dt", "total_beds", "hospital_name"]
    )
    wide["fy_end_dt"] = pd.to_datetime(wide["fy_end_dt"])
    wide["hospital_name"] = wide["hospital_name"].astype("string")
    return wide


def _puf(rows: list[tuple]) -> pd.DataFrame:
    puf = pd.DataFrame(
        rows,
        columns=[
            "rpt_rec_num",
            "Provider CCN",
            "Fiscal Year End Date",
            "Number of Beds",
            "Hospital Name",
        ],
    ).astype("string")
    puf["rpt_rec_num"] = puf["rpt_rec_num"].astype("int64")
    return puf


def test_every_mapped_variable_is_in_the_dictionary() -> None:
    assert set(PUF_COLUMNS) <= {v.name for v in load_dictionary()}


def test_equal_values_agree_and_empty_pairs_are_not_counted() -> None:
    wide = _wide(
        [
            (1, "010001", "2023-09-30", 100.0, "ALPHA GENERAL"),
            (2, "010002", "2023-12-31", None, "BETA MEMORIAL "),
        ]
    )
    puf = _puf(
        [
            (1, "010001", "09/30/2023", "100", "ALPHA GENERAL"),
            (2, "010002", "12/31/2023", None, "BETA MEMORIAL"),
        ]
    )
    result = compare_to_puf(wide, puf, COLUMNS)
    assert (result.matched, result.only_hcris, result.only_puf) == (2, 0, 0)
    assert result.all_equal
    summary = result.summary.set_index("variable")
    assert summary.loc["total_beds", ["equal", "differ"]].tolist() == [1, 0]
    assert summary.loc["hospital_name", "equal"] == 2


def test_differences_and_one_sided_values_are_reported() -> None:
    wide = _wide(
        [
            (1, "010001", "2023-09-30", 100.0, "ALPHA GENERAL"),
            (2, "010002", "2023-12-31", 50.0, "BETA MEMORIAL"),
            (3, "010003", "2023-12-31", None, "GAMMA"),
        ]
    )
    puf = _puf(
        [
            (1, "010001", "09/30/2023", "101", "ALPHA GENERAL"),
            (2, "010002", "12/31/2023", None, "BETA MEMORIAL"),
            (3, "010003", "12/31/2023", "7", "GAMMA"),
        ]
    )
    result = compare_to_puf(wide, puf, COLUMNS)
    assert not result.all_equal
    beds = result.summary.set_index("variable").loc["total_beds"]
    assert beds[["equal", "differ", "only_hcris", "only_puf"]].tolist() == [0, 1, 1, 1]
    assert result.differences["rpt_rec_num"].tolist() == [1, 2, 3]
    assert result.differences.iloc[0][["hcris", "puf"]].tolist() == [100.0, 101.0]


def test_numbers_must_match_exactly() -> None:
    """A ratio that is off in the sixth decimal place is a difference."""
    wide = _wide([(1, "010001", "2023-09-30", 0.254981, "ALPHA GENERAL")])
    puf = _puf([(1, "010001", "09/30/2023", "0.254982", "ALPHA GENERAL")])
    result = compare_to_puf(wide, puf, COLUMNS)
    assert result.summary.set_index("variable").loc["total_beds", "differ"] == 1


def test_unmatched_reports_are_counted_separately_not_compared() -> None:
    """Report 2 was reprocessed: CMS's file still has it as record 9 with an older value."""
    wide = _wide(
        [
            (1, "010001", "2023-09-30", 100.0, "ALPHA GENERAL"),
            (2, "010002", "2023-12-31", 50.0, "BETA MEMORIAL"),
            (4, "010004", "2023-06-30", 10.0, "DELTA"),
        ]
    )
    puf = _puf(
        [
            (1, "010001", "09/30/2023", "100", "ALPHA GENERAL"),
            (9, "10002", "12/31/2023", "45", "BETA MEMORIAL"),
        ]
    )
    result = compare_to_puf(wide, puf, COLUMNS)
    assert (result.matched, result.only_hcris, result.only_puf) == (1, 2, 1)
    assert result.reprocessed == 1
    assert result.all_equal


def test_a_mapped_column_missing_from_the_data_is_an_error() -> None:
    wide = _wide([(1, "010001", "2023-09-30", 100.0, "ALPHA GENERAL")])
    puf = _puf([(1, "010001", "09/30/2023", "100", "ALPHA GENERAL")])
    with pytest.raises(KeyError, match="Number of Licensed Beds"):
        compare_to_puf(wide, puf, {"total_beds": "Number of Licensed Beds"})


def test_catalog_lookup_picks_the_csv_for_the_year() -> None:
    catalog = {
        "dataset": [
            {
                "title": "Some Other Dataset",
                "distribution": [{"downloadURL": "https://x.example/CostReport_2023_Final.csv"}],
            },
            {
                "title": "Hospital Provider Cost Report : 2022-12-06",
                "distribution": [
                    {"accessURL": "https://data.example/api/2022"},
                    {"downloadURL": "https://data.example/abc/CostReport_2022_Final.csv"},
                ],
            },
            {
                "title": "Hospital Provider Cost Report : 2023-12-06",
                "distribution": [
                    {"accessURL": "https://data.example/api/2023"},
                    {"downloadURL": "https://data.example/def/CostReport_2023_Final.csv"},
                ],
            },
        ]
    }
    assert _puf_url_from_catalog(catalog, 2023) == (
        "https://data.example/def/CostReport_2023_Final.csv"
    )
    with pytest.raises(LookupError):
        _puf_url_from_catalog(catalog, 2010)
