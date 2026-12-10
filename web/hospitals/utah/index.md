# Utah nonprofit hospital charity care (TY2022)

trove matches 5 nonprofit hospital systems in Utah across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 4 have both figures reported; none meet all four single-facility, same-period criteria for the ranked index.

The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Other matched nonprofit hospital systems in Utah (5)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Ihc Health Services Inc](https://troveproject.com/hospitals/#h=942854057) | Murray | 94-2854057 | 23 | $150.5M | not reported | 2022-12-31 |
| [Uintah Basin Medical Center](https://troveproject.com/hospitals/#h=870276435) | Roosevelt | 87-0276435 | 1 | $320K | $286K | 2023-06-30 |
| [Central Valley Medical Center](https://troveproject.com/hospitals/#h=870419324) | Nephi | 87-0419324 | 1 | $394K | $313K | 2023-06-30 |
| [Moab Regional Hospital](https://troveproject.com/hospitals/#h=870543342) | Moab | 87-0543342 | 1 | $487K | $2.2M | 2022-12-31 |
| [Blue Mountain Hospital](https://troveproject.com/hospitals/#h=200743054) | Blanding | 20-0743054 | 1 | $22K | $22K | 2023-09-30 |

## Query Utah hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'UT' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/utah/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
