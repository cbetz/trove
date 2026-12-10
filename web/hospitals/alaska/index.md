# Alaska nonprofit hospital charity care (TY2022)

trove matches 5 nonprofit hospital systems in Alaska across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 4 have both figures reported, and 1 meets the single-facility, same-period criteria for the ranked index.

Among the 1 ranked single-facility hospitals in Alaska, 0 list direct offsetting revenue in IRS line 7a column (d) and 0 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Alaska (1)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 482 | [South Peninsula Hospital](https://troveproject.com/hospitals/south-peninsula-hospital/index.md) | Homer | $1.1M | $1.1M | +$5K | 0% |

## Other matched nonprofit hospital systems in Alaska (4)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Central Peninsula General Hospital](https://troveproject.com/hospitals/#h=920077523) | Soldotna | 92-0077523 | 1 | $2.2M | $2.6M | 2023-06-30 |
| [Fairbanks Memorial](https://troveproject.com/hospitals/#h=813021580) | Fairbanks | 81-3021580 | 1 | $705K | $1.1M | 2022-12-31 |
| [Mat-su Regional Med Ctr](https://troveproject.com/hospitals/#h=920019395) | Palmer | 92-0019395 | 1 | $275K | $2.3M | 2022-12-31 |
| [Petersburg Medical Center](https://troveproject.com/hospitals/#h=926001607) | Petersburg | 92-6001607 | 1 | not reported | $351K | 2023-06-30 |

## Query Alaska hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'AK' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/alaska/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
