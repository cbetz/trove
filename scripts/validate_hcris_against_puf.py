"""Compare dictionary variables with CMS's Hospital Provider Cost Report file.

Run with ``uv run python scripts/validate_hcris_against_puf.py [YEAR]``. Downloads
(and caches under data/raw/) the HCRIS ZIP and CMS's file for the fiscal year,
then prints how many reports the two share and, per variable, how often they
agree. Exits non-zero if any compared value differs.
"""

from __future__ import annotations

import argparse
import sys
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd
from hcris import download_year, parse_zip, pivot_wide
from hcris.puf import compare_to_puf, download_puf, read_puf

pd.set_option("display.width", 220)
pd.set_option("display.max_colwidth", 60)


def _file_date(path: Path) -> str:
    return datetime.fromtimestamp(path.stat().st_mtime, tz=UTC).date().isoformat()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("year", type=int, nargs="?", default=2023)
    parser.add_argument("--force", action="store_true", help="download both files again")
    parser.add_argument("--show", type=int, default=20, help="differing values to print")
    args = parser.parse_args()

    zip_path = download_year(args.year, force=args.force)
    puf_path = download_puf(args.year, force=args.force)
    files = parse_zip(zip_path)
    result = compare_to_puf(pivot_wide(files), read_puf(puf_path))

    print(f"HCRIS ZIP:   {zip_path} (downloaded {_file_date(zip_path)})")
    print(f"             latest processing date {files.rpt['proc_dt'].max().date()}")
    print(f"CMS file:    {puf_path} (downloaded {_file_date(puf_path)})\n")
    print(f"Reports in both files:      {result.matched:>6,}")
    print(f"Only in the HCRIS ZIP:      {result.only_hcris:>6,}")
    print(f"Only in CMS's file:         {result.only_puf:>6,}")
    print(
        f"  of those, same provider and period under another record number: "
        f"{result.reprocessed:,}\n"
    )
    print("Per variable, over reports in both files with a value on either side:\n")
    print(result.summary.to_string(index=False))

    if result.all_equal:
        print(f"\nAll {len(result.summary)} variables agree on every report in both files.")
        return 0
    print(f"\n{len(result.differences):,} value(s) differ. First {args.show}:\n")
    print(result.differences.head(args.show).to_string(index=False))
    return 1


if __name__ == "__main__":
    sys.exit(main())
