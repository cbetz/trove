# New Mexico nonprofit hospital charity care (TY2022)

trove matches 10 nonprofit hospital systems in New Mexico across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 10 have both figures reported, and 2 meet the single-facility, same-period criteria for the ranked index.

Among the 2 ranked single-facility hospitals in New Mexico, 1 list direct offsetting revenue in IRS line 7a column (d) and 2 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in New Mexico (2)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 166 | [Gerald Champion Regional Medical Ctr](https://troveproject.com/hospitals/gerald-champion-regional-medical-ctr/index.md) | Alamogordo | $4.9M | $2.2M | −$2.7M | 55% |
| 438 | [St. Vincent Hospital](https://troveproject.com/hospitals/st-vincent-hospital/index.md) | Santa Fe | $10.2M | $10.4M | +$234K | 2% |

## Other matched nonprofit hospital systems in New Mexico (8)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Presbyterian Healthcare Services](https://troveproject.com/hospitals/#h=850105601) | Albuquerque | 85-0105601 | 7 | $54.1M | $43.1M | 2022-12-31 |
| [San Juan Regional Medical Center](https://troveproject.com/hospitals/#h=850127924) | Farmington | 85-0127924 | 1 | $495K | $1.3M | 2023-06-30 |
| [Holy Cross Hospital](https://troveproject.com/hospitals/#h=850289839) | Taos | 85-0289839 | 1 | $42K | $62K | 2023-05-31 |
| [Rehoboth Mckinley Christian Hospital](https://troveproject.com/hospitals/#h=850313268) | Gallup | 85-0313268 | 1 | $255K | $233K | 2022-12-31 |
| [Artesia General Hospital](https://troveproject.com/hospitals/#h=742851819) | Artesia | 74-2851819 | 1 | $345K | $275K | 2023-06-30 |
| [Cibola General Hospital](https://troveproject.com/hospitals/#h=850141285) | Grants | 85-0141285 | 1 | $730K | $544K | 2023-06-30 |
| [Covenant Health Hobbs Hospital](https://troveproject.com/hospitals/#h=844273963) | Hobbs | 84-4273963 | 1 | $2.0M | $2.5M | 2022-12-31 |
| [Union County Gen. Hospital](https://troveproject.com/hospitals/#h=850442957) | Clayton | 85-0442957 | 1 | $138K | $84K | 2023-06-30 |

## Query New Mexico hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'NM' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/new-mexico/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
