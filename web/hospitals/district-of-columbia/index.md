# District of Columbia nonprofit hospital charity care (TY2022)

trove matches 5 nonprofit hospital systems in District of Columbia across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 4 have both figures reported, and 2 meet the single-facility, same-period criteria for the ranked index.

Among the 2 ranked single-facility hospitals in District of Columbia, 0 list direct offsetting revenue in IRS line 7a column (d) and 0 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in District of Columbia (2)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 53 | [Washington Hospital Center](https://troveproject.com/hospitals/washington-hospital-center/index.md) | Washington | $15.6M | $24.0M | +$8.4M | 35% |
| 208 | [Sibley Memorial Hospital](https://troveproject.com/hospitals/sibley-memorial-hospital/index.md) | Washington | $3.9M | $5.9M | +$2.0M | 34% |

## Other matched nonprofit hospital systems in District of Columbia (3)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Childrens Hospital](https://troveproject.com/hospitals/#h=530196580) | Washington | 53-0196580 | 1 | $7.6M | not reported | 2023-06-30 |
| [Georgetown University Hospital](https://troveproject.com/hospitals/#h=522218584) | Washington | 52-2218584 | 1 | $6.2M | $5.8M | 2023-06-30 |
| [Howard University Hospital](https://troveproject.com/hospitals/#h=530204707) | Washington | 53-0204707 | 1 | $3.6M | $3.3M | 2023-06-30 |

## Query District of Columbia hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'DC' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/district-of-columbia/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
