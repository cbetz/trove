# Delaware nonprofit hospital charity care (TY2022)

trove matches 6 nonprofit hospital systems in Delaware across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 5 have both figures reported, and 3 meet the single-facility, same-period criteria for the ranked index.

Among the 3 ranked single-facility hospitals in Delaware, 1 list direct offsetting revenue in IRS line 7a column (d) and 0 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Delaware (3)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 66 | [Christiana Care Health System](https://troveproject.com/hospitals/christiana-care-health-system/index.md) | Wilmington | $16.0M | $23.5M | +$7.6M | 32% |
| 316 | [Nanticoke Memorial Hospital](https://troveproject.com/hospitals/nanticoke-memorial-hospital/index.md) | Seaford | $1.5M | $2.4M | +$932K | 38% |
| 416 | [Beebe Medical Center](https://troveproject.com/hospitals/beebe-medical-center/index.md) | Lewes | $4.3M | $4.0M | −$316K | 7% |

## Other matched nonprofit hospital systems in Delaware (3)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [The Nemours Foundation](https://troveproject.com/hospitals/#h=590634433) | Wilmington | 59-0634433 | 2 | $14.4M | not reported | 2022-12-31 |
| [Bayhealth Medical Center Inc](https://troveproject.com/hospitals/#h=510064318) | Dover | 51-0064318 | 2 | $14.3M | $19.0M | 2023-06-30 |
| [St. Francis Hospital Wilmington](https://troveproject.com/hospitals/#h=510064326) | Wilmington | 51-0064326 | 1 | $2.7M | $4.3M | 2023-06-30 |

## Query Delaware hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'DE' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/delaware/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
