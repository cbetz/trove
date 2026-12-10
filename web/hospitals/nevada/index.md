# Nevada nonprofit hospital charity care (TY2022)

trove matches 6 nonprofit hospital systems in Nevada across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 6 have both figures reported; none meet all four single-facility, same-period criteria for the ranked index.

The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Other matched nonprofit hospital systems in Nevada (6)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Renown Regional Medical Center](https://troveproject.com/hospitals/#h=880213754) | Reno | 88-0213754 | 1 | $3.9M | $12.9M | 2022-12-31 |
| [Carson Tahoe Regional Healthcare](https://troveproject.com/hospitals/#h=880502320) | Carson City | 88-0502320 | 1 | $2.9M | $3.4M | 2022-12-31 |
| [Renown South Meadows Med Ctr](https://troveproject.com/hospitals/#h=460517825) | Reno | 46-0517825 | 1 | $127K | $841K | 2022-12-31 |
| [Carson Valley Medical Center](https://troveproject.com/hospitals/#h=880405927) | Gardnerville | 88-0405927 | 1 | $899K | $730K | 2022-12-31 |
| [Boulder City Hospital](https://troveproject.com/hospitals/#h=880065829) | Boulder City | 88-0065829 | 1 | $20K | $20K | 2022-12-31 |
| [South Lyon Medical Center](https://troveproject.com/hospitals/#h=880256932) | Yerington | 88-0256932 | 1 | $147K | $274K | 2023-03-31 |

## Query Nevada hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'NV' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/nevada/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
