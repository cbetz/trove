# Wyoming nonprofit hospital charity care (TY2022)

trove matches 4 nonprofit hospital systems in Wyoming across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 4 have both figures reported, and 1 meets the single-facility, same-period criteria for the ranked index.

Among the 1 ranked single-facility hospitals in Wyoming, 0 list direct offsetting revenue in IRS line 7a column (d) and 1 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Wyoming (1)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 122 | [Wyoming Medical Center](https://troveproject.com/hospitals/wyoming-medical-center/index.md) | Casper | $18.8M | $23.1M | +$4.3M | 19% |

## Other matched nonprofit hospital systems in Wyoming (3)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Ivinson Memorial Hospital](https://troveproject.com/hospitals/#h=300975387) | Laramie | 30-0975387 | 1 | $1.8M | $1.5M | 2023-06-30 |
| [Powell Valley Health Care](https://troveproject.com/hospitals/#h=830300467) | Powell | 83-0300467 | 1 | $167K | $191K | 2023-06-30 |
| [Hot Springs County Memorial](https://troveproject.com/hospitals/#h=836000182) | Thermopolis | 83-6000182 | 1 | $547K | $560K | 2023-06-30 |

## Query Wyoming hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'WY' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/wyoming/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
