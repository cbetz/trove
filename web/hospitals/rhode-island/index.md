# Rhode Island nonprofit hospital charity care (TY2022)

trove matches 8 nonprofit hospital systems in Rhode Island across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 8 have both figures reported, and 4 meet the single-facility, same-period criteria for the ranked index.

Among the 4 ranked single-facility hospitals in Rhode Island, 4 list direct offsetting revenue in IRS line 7a column (d) and 4 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Rhode Island (4)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 212 | [The Miriam Hospital](https://troveproject.com/hospitals/the-miriam-hospital/index.md) | Providence | $8.7M | $6.7M | −$2.0M | 23% |
| 266 | [Women & Infants Hospital](https://troveproject.com/hospitals/women-infants-hospital/index.md) | Providence | $2.2M | $3.6M | +$1.4M | 39% |
| 342 | [Newport Hospital](https://troveproject.com/hospitals/newport-hospital/index.md) | Newport | $1.0M | $1.8M | +$757K | 43% |
| 363 | [Rhode Island Hospital](https://troveproject.com/hospitals/rhode-island-hospital/index.md) | Providence | $20.3M | $20.9M | +$620K | 3% |

## Other matched nonprofit hospital systems in Rhode Island (4)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Prime Healthcare Foundation Inc](https://troveproject.com/hospitals/#h=208065139) | Woonsocket | 20-8065139 | 10 | $9.0M | $5.4M | 2022-12-31 |
| [Kent County Memorial Hospital](https://troveproject.com/hospitals/#h=50258896) | Warwick | 05-0258896 | 1 | $1.5M | $2.2M | 2023-09-30 |
| [South County Hospital](https://troveproject.com/hospitals/#h=50445136) | Wakefield | 05-0445136 | 1 | $1.8M | $378K | 2023-09-30 |
| [The Westerly Hospital](https://troveproject.com/hospitals/#h=460543230) | Westerly | 46-0543230 | 1 | $578K | $1.4M | 2023-09-30 |

## Query Rhode Island hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'RI' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/rhode-island/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
