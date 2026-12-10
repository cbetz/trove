"""Build ready-to-upload Hugging Face Datasets and Kaggle mirror bundles.

Copies the published Parquet/CSV files from ``web/data/`` into two
self-contained upload folders under ``dist/`` (gitignored):

- ``dist/huggingface/`` — complete Hugging Face Datasets repo with a valid
  Dataset Card (``README.md`` + YAML ``configs:`` so the HF Dataset Viewer
  auto-loads all six Parquet tables) and ``data/*.parquet``.
- ``dist/kaggle/`` — complete Kaggle dataset package with
  ``dataset-metadata.json`` and the published CSV/Parquet tables.

Usage: ``uv run python scripts/build_distribution_bundles.py``
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

DATA = Path("web/data")
DIST = Path("dist")
HF_DIR = DIST / "huggingface"
KAGGLE_DIR = DIST / "kaggle"

PARQUET_CONFIGS: list[tuple[str, str, str]] = [
    (
        "community_benefit_gap_2022",
        "community_benefit_gap_2022.parquet",
        "IRS Form 990 Schedule H line 7a vs CMS Worksheet S-10 line 23 for 2,099 matched U.S. nonprofit hospital systems (TY2022)",
    ),
    (
        "hcris_2022_wide",
        "hcris_2022_wide.parquet",
        "CMS HCRIS Hospital 2552-10 FY2022 wide table (6,069 cost reports, 52 named variables)",
    ),
    (
        "hcris_2023_wide",
        "hcris_2023_wide.parquet",
        "CMS HCRIS Hospital 2552-10 FY2023 wide table (6,109 cost reports, 52 named variables)",
    ),
    (
        "schedule_h_2022",
        "schedule_h_2022.parquet",
        "IRS Form 990 Schedule H Part I returns for tax year 2022 (2,360 returns, columns c/d/e)",
    ),
    (
        "fda_approvals_nme_recent",
        "fda_approvals_nme_recent.parquet",
        "332 FDA novel drug approvals (2021-2026: 296 CDER + 36 CBER cell/gene therapies) with document links",
    ),
    (
        "fda_nme_compilation",
        "fda_nme_compilation.parquet",
        "1,387 FDA CDER novel drug and new biologic approvals (1985-2025) converted from FDA's Excel workbook",
    ),
]


def render_hf_card() -> str:
    config_yaml = []
    for name, fname, _ in PARQUET_CONFIGS:
        default_line = "    default: true\n" if name == "community_benefit_gap_2022" else ""
        config_yaml.append(
            f"  - config_name: {name}\n{default_line}    data_files:\n      - split: train\n        path: data/{fname}"
        )
    table_rows = "\n".join(
        f"| `{name}` | `data/{fname}` | {desc} |" for name, fname, desc in PARQUET_CONFIGS
    )
    return f"""---
pretty_name: trove — U.S. Nonprofit Hospital Filings (IRS 990 + CMS HCRIS) & FDA Novel Drug Approvals
license: mit
language:
  - en
task_categories:
  - tabular-classification
  - tabular-regression
  - question-answering
tags:
  - healthcare
  - hospitals
  - charity-care
  - medicare
  - cms
  - hcris
  - irs-990
  - fda
  - drug-approvals
  - public-health
  - duckdb
  - parquet
size_categories:
  - 10K<n<100K
configs:
{chr(10).join(config_yaml)}
---

# trove — U.S. Healthcare Filings (CMS HCRIS, IRS 990 Schedule H, and FDA Novel Drug Approvals)

Mirror of the open-source Parquet tables published by **[trove](https://troveproject.com)** ([GitHub repository](https://github.com/cbetz/trove)).

Public-domain U.S. healthcare data that is widely cited but difficult to work with raw:
1. **Nonprofit hospital charity care (TY2022):** IRS Form 990 Schedule H (Part I, line 7a) set side by side with CMS Medicare Cost Report Worksheet S-10 (line 23) across **2,099 matched hospital systems**, with the filing components (IRS columns c/d/e, S-10 uninsured/insured columns, S-10 line 5 Medicaid DSH/provider taxes, fiscal periods, cost report status, and home-county CDC SVI). Also includes pivoted wide HCRIS FY2022/FY2023 and IRS Schedule H TY2022 tables.
2. **FDA novel drug approvals (1985–2026):** All **1,387 CDER novel approvals (1985–2025)** converted from FDA's Excel compilation plus **332 detailed recent approvals (2021–2026: 296 CDER + 36 CBER cell & gene therapies)** with direct links to FDA labels, approval letters, review packages, and Drug Trials Snapshots.

- **Web lookups & 51 state tables:** [troveproject.com/hospitals/](https://troveproject.com/hospitals/) · [troveproject.com/drugs/](https://troveproject.com/drugs/)
- **Source code, parsers & Claude Code skills (MIT):** [github.com/cbetz/trove](https://github.com/cbetz/trove)
- **LLM/Agent index:** [troveproject.com/llms.txt](https://troveproject.com/llms.txt) · [llms-full.txt](https://troveproject.com/llms-full.txt)

## Included Tables

| Config | File | Description |
|---|---|---|
{table_rows}

## Quickstart

### Python (`datasets`)
```python
from datasets import load_dataset

hospitals = load_dataset("cbetz/trove-us-healthcare", "community_benefit_gap_2022", split="train")
fda = load_dataset("cbetz/trove-us-healthcare", "fda_nme_compilation", split="train")
```

### DuckDB (direct HTTPS read from troveproject.com)
```sql
SELECT hospital_name,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT              AS cms_s10_line23,
       hcris_medicaid_dsh_supplemental::BIGINT      AS cms_s10_line5
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE sched_h_organization_name ILIKE '%yale%';
```

## Important Methodological Notes

- **The two hospital charity-care lines are defined differently.** IRS Schedule H instructions (Worksheet 1, line 4) allow filers to include Medicaid/provider taxes in line 7a under stated conditions, with pool revenue in column (d); CMS keeps Medicaid DSH/supplemental payments net of provider taxes on Worksheet S-10 line 5, separate from line 23. A difference between the two figures is a reason to inspect both filings, not by itself evidence that either filing is incorrect.
- **Missing is not zero.** CMS HCRIS numeric files omit zeros; absent S-10 line 23 values are published as `NULL`, never `0`.

## Sources & Licensing

- **Code & packaging:** MIT License ([github.com/cbetz/trove](https://github.com/cbetz/trove)).
- **Underlying federal data:** U.S. government works in the public domain — CMS HCRIS Hospital Form 2552-10 (FY2022–FY2023), IRS Form 990 e-file Schedule H (TY2022), CDC/ATSDR Social Vulnerability Index (2022), FDA Novel Drug Approvals / CBER Approved Cellular and Gene Therapy Products / Drugs@FDA / CDER NME Compilation.
- **CCN ↔ EIN Crosswalk:** Community Benefit Insight (RTI International / RWJF, Dec 2024; DOI `10.3768/rtipress.2023.op.0080.2302`).
- Not medical, legal, or financial advice.
"""


def build_huggingface() -> Path:
    if HF_DIR.exists():
        shutil.rmtree(HF_DIR)
    (HF_DIR / "data").mkdir(parents=True, exist_ok=True)
    for _, fname, _ in PARQUET_CONFIGS:
        shutil.copy2(DATA / fname, HF_DIR / "data" / fname)
    (HF_DIR / "README.md").write_text(render_hf_card())
    return HF_DIR


def build_kaggle() -> Path:
    if KAGGLE_DIR.exists():
        shutil.rmtree(KAGGLE_DIR)
    KAGGLE_DIR.mkdir(parents=True, exist_ok=True)
    kaggle_files = [
        "community_benefit_gap_2022.csv",
        "fda_nme_compilation.csv",
        "community_benefit_gap_2022.parquet",
        "hcris_2022_wide.parquet",
        "hcris_2023_wide.parquet",
        "schedule_h_2022.parquet",
        "fda_approvals_nme_recent.parquet",
        "fda_nme_compilation.parquet",
    ]
    for fname in kaggle_files:
        shutil.copy2(DATA / fname, KAGGLE_DIR / fname)

    meta = {
        "title": "U.S. Hospital Charity Care (IRS 990 vs CMS HCRIS) & FDA Drug Approvals",
        "subtitle": "2,099 nonprofit hospital systems (TY2022) + 1,387 FDA novel drug approvals (1985-2026)",
        "id": "cbetz/trove-us-healthcare-filings",
        "licenses": [{"name": "MIT"}],
        "keywords": [
            "healthcare",
            "hospitals",
            "medicare",
            "fda",
            "public health",
            "pharmaceuticals",
            "us government",
            "nonprofit",
        ],
        "description": (
            "Parsed, joined public-domain U.S. healthcare filings from trove "
            "(https://troveproject.com | https://github.com/cbetz/trove).\n\n"
            "1. Hospital charity care (TY2022): IRS Form 990 Schedule H Part I line 7a set side by "
            "side with CMS Medicare Cost Report Worksheet S-10 line 23 for 2,099 matched nonprofit "
            "hospital systems, plus wide HCRIS FY2022/FY2023 and Schedule H TY2022 Parquet tables.\n"
            "2. FDA novel drug approvals: 1,387 CDER novel approvals (1985-2025) converted from "
            "FDA's Excel compilation plus 332 detailed recent approvals (2021-2026: 296 CDER + 36 "
            "CBER cell and gene therapies) with direct links to FDA labels, approval letters, and "
            "review packages.\n\n"
            "All underlying federal filings are public-domain U.S. government works; parsers and "
            "packaging are MIT-licensed. Browse interactive lookups, 51 state tables, and 493 "
            "per-hospital pages at https://troveproject.com."
        ),
    }
    (KAGGLE_DIR / "dataset-metadata.json").write_text(json.dumps(meta, indent=2) + "\n")
    return KAGGLE_DIR


def main() -> None:
    hf = build_huggingface()
    kg = build_kaggle()
    print(
        f"  → built Hugging Face bundle at {hf}/ ({len(PARQUET_CONFIGS)} Parquet tables + README.md)"
    )
    print(f"  → built Kaggle bundle at {kg}/ (CSV + Parquet tables + dataset-metadata.json)")


if __name__ == "__main__":
    main()
