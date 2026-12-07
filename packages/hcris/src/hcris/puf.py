"""Check dictionary variables against CMS's Hospital Provider Cost Report file.

CMS publishes its own one-row-per-report summary of the 2552-10 cost reports
(https://data.cms.gov/provider-compliance/cost-reports/hospital-provider-cost-report),
built from the same HCRIS extract and keyed on ``rpt_rec_num``. Its data
dictionary gives the worksheet, line and column behind each column, so a
variable here that reads the same cell should carry the same value. Comparing
the two is an independent check on the dictionary and the resolver.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from urllib.request import Request, urlopen

import pandas as pd

from hcris.download import USER_AGENT

CMS_CATALOG_URL: str = "https://data.cms.gov/data.json"
PUF_TITLE: str = "Hospital Provider Cost Report"

# Dictionary variable -> column of CMS's file that reads the same cell, per the
# CMS data dictionary. ``total_patient_revenue`` is the one exception: CMS reads
# G-3 line 1 and the variable reads G-2 line 28 column 3, which the form
# carries forward to that line.
PUF_COLUMNS: dict[str, str] = {
    "hospital_name": "Hospital Name",
    "ownership_type": "Type of Control",
    "total_beds": "Number of Beds",
    "total_beds_grand": "Number of Beds + Total for all Subproviders",
    "beds_adult_and_pediatric": "Hospital Number of Beds For Adults & Peds",
    "total_bed_days_available": "Hospital Total Bed Days Available For Adults & Peds",
    "inpatient_bed_days_utilized": (
        "Hospital Total Days (V + XVIII + XIX + Unknown) For Adults & Peds"
    ),
    "total_discharges": "Hospital Total Discharges (V + XVIII + XIX + Unknown) For Adults & Peds",
    "inpatient_total_revenue": "Inpatient Revenue",
    "outpatient_total_revenue": "Outpatient Revenue",
    "total_patient_revenue": "Total Patient Revenue",
    "net_patient_revenue": "Net Patient Revenue",
    "total_operating_expenses": "Less Total Operating Expense",
    "other_income": "Total Other Income",
    "total_other_expenses": "Total Other Expenses",
    "cost_to_charge_ratio": "Cost To Charge Ratio",
    "medicaid_net_revenue": "Net Revenue from Medicaid",
    "charity_care_cost": "Cost of Charity Care",
    "total_bad_debt": "Total Bad Debt Expense",
    "uncompensated_care_cost": "Cost of Uncompensated Care",
    "unreimbursed_and_uncompensated_care_cost": "Total Unreimbursed and Uncompensated Care",
}

_SUMMARY_COLUMNS = ["variable", "puf_column", "equal", "differ", "only_hcris", "only_puf"]


@dataclass(frozen=True)
class PufComparison:
    """Result of :func:`compare_to_puf`.

    CMS's file can lag the HCRIS ZIP: a report that was reprocessed gets a new
    ``rpt_rec_num``, so the two files hold different versions of it and neither
    record number finds a partner. Those reports are counted, never compared.
    """

    matched: int
    only_hcris: int
    only_puf: int
    # Unmatched reports whose provider and period also appear, under another
    # record number, among the other file's unmatched reports.
    reprocessed: int
    # One row per compared variable. Counts are over matched reports where at
    # least one side has a value: ``equal``, ``differ``, and a value on one
    # side only (``only_hcris`` / ``only_puf``).
    summary: pd.DataFrame
    # One row per (report, variable) that is not ``equal``.
    differences: pd.DataFrame

    @property
    def all_equal(self) -> bool:
        return self.differences.empty


def find_puf_url(year: int, catalog_url: str = CMS_CATALOG_URL) -> str:
    """Look up the CSV download URL for one year of CMS's file.

    CMS republishes the file under a new path at each refresh, so the address
    is read from the data.cms.gov catalog instead of being built from the year.
    """
    req = Request(catalog_url, headers={"User-Agent": USER_AGENT})
    with urlopen(req) as resp:
        catalog = json.load(resp)
    return _puf_url_from_catalog(catalog, year)


def _puf_url_from_catalog(catalog: Mapping, year: int) -> str:
    suffix = f"CostReport_{year}_Final.csv"
    for dataset in catalog.get("dataset", ()):
        # The catalog lists each year as its own dataset, titled
        # "Hospital Provider Cost Report : 2023-12-06".
        if not (dataset.get("title") or "").startswith(PUF_TITLE):
            continue
        for distribution in dataset.get("distribution", ()):
            url = distribution.get("downloadURL") or ""
            if url.endswith(suffix):
                return url
    raise LookupError(f"no {PUF_TITLE!r} CSV for {year} in the CMS catalog")


def download_puf(
    year: int,
    cache_dir: Path | str = "data/raw/cms_puf",
    *,
    force: bool = False,
) -> Path:
    """Download one year of CMS's file to cache_dir and return its path.

    Reuses the cached file if present unless ``force=True``. CMS refreshes the
    file about quarterly, like the HCRIS ZIPs; refresh both together.
    """
    cache = Path(cache_dir)
    cache.mkdir(parents=True, exist_ok=True)
    target = cache / f"CostReport_{year}_Final.csv"
    if target.exists() and not force:
        return target

    req = Request(find_puf_url(year), headers={"User-Agent": USER_AGENT})
    tmp = target.with_suffix(".csv.partial")
    with urlopen(req) as resp, tmp.open("wb") as f:
        while chunk := resp.read(1 << 20):
            f.write(chunk)
    tmp.replace(target)
    return target


def read_puf(path: Path | str) -> pd.DataFrame:
    """Read CMS's file with every column as text, so no value is reinterpreted."""
    puf = pd.read_csv(path, dtype="string", encoding="utf-8-sig")
    puf["rpt_rec_num"] = puf["rpt_rec_num"].astype("int64")
    return puf


def compare_to_puf(
    wide: pd.DataFrame,
    puf: pd.DataFrame,
    columns: Mapping[str, str] | None = None,
) -> PufComparison:
    """Compare ``pivot_wide`` output with CMS's file, report by report.

    Reports are joined on ``rpt_rec_num``. Joining on provider and period would
    pair different versions of a reprocessed report, whose values can differ.
    Numbers must match exactly and text must match after trimming; a cell
    that is empty on both sides is neither a match nor a difference.
    """
    if columns is None:
        columns = PUF_COLUMNS
    absent = sorted(set(columns) - set(wide.columns))
    absent += sorted(set(columns.values()) - set(puf.columns))
    if absent:
        raise KeyError(f"columns to compare are not in the data: {absent}")

    merged = wide.merge(puf, on="rpt_rec_num", how="inner")
    hcris_only = wide[~wide["rpt_rec_num"].isin(puf["rpt_rec_num"])]
    puf_only = puf[~puf["rpt_rec_num"].isin(wide["rpt_rec_num"])]

    rows = []
    differences = []
    for variable, puf_column in columns.items():
        ours, theirs = merged[variable], merged[puf_column]
        if pd.api.types.is_numeric_dtype(ours):
            ours = ours.astype("float64")
            theirs = pd.to_numeric(theirs, errors="coerce").astype("float64")
            same = ours == theirs
        else:
            ours = ours.astype("string").str.strip()
            theirs = theirs.astype("string").str.strip()
            same = (ours == theirs).fillna(False)
        has_ours, has_theirs = ours.notna(), theirs.notna()
        differ = has_ours & has_theirs & ~same
        rows.append(
            {
                "variable": variable,
                "puf_column": puf_column,
                "equal": int((has_ours & has_theirs & same).sum()),
                "differ": int(differ.sum()),
                "only_hcris": int((has_ours & ~has_theirs).sum()),
                "only_puf": int((~has_ours & has_theirs).sum()),
            }
        )
        unequal = differ | (has_ours ^ has_theirs)
        if unequal.any():
            differences.append(
                pd.DataFrame(
                    {
                        "rpt_rec_num": merged.loc[unequal, "rpt_rec_num"],
                        "variable": variable,
                        "hcris": ours[unequal].astype("object"),
                        "puf": theirs[unequal].astype("object"),
                    }
                )
            )

    return PufComparison(
        matched=len(merged),
        only_hcris=len(hcris_only),
        only_puf=len(puf_only),
        reprocessed=_count_reprocessed(hcris_only, puf_only),
        summary=pd.DataFrame(rows, columns=_SUMMARY_COLUMNS),
        differences=(
            pd.concat(differences, ignore_index=True)
            if differences
            else pd.DataFrame(columns=["rpt_rec_num", "variable", "hcris", "puf"])
        ),
    )


def _count_reprocessed(hcris_only: pd.DataFrame, puf_only: pd.DataFrame) -> int:
    """HCRIS-only reports whose CCN and period end also sit among CMS's unmatched rows."""
    needed = {"Provider CCN", "Fiscal Year End Date"}
    if hcris_only.empty or puf_only.empty or not needed.issubset(puf_only.columns):
        return 0
    ours = set(zip(hcris_only["prvdr_num"], hcris_only["fy_end_dt"].dt.date, strict=True))
    period_end = pd.to_datetime(puf_only["Fiscal Year End Date"], format="%m/%d/%Y").dt.date
    theirs = set(zip(puf_only["Provider CCN"].str.zfill(6), period_end, strict=True))
    return len(ours & theirs)
