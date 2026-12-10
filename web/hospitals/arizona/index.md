# Arizona nonprofit hospital charity care (TY2022)

trove matches 24 nonprofit hospital systems in Arizona across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 20 have both figures reported, and 4 meet the single-facility, same-period criteria for the ranked index.

Among the 4 ranked single-facility hospitals in Arizona, 0 list direct offsetting revenue in IRS line 7a column (d) and 1 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Arizona (4)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 18 | [Western Regional Medical Center](https://troveproject.com/hospitals/western-regional-medical-center/index.md) | Goodyear | $1.1M | $18.1M | +$16.9M | 94% |
| 23 | [Flagstaff Medical Center](https://troveproject.com/hospitals/flagstaff-medical-center/index.md) | Flagstaff | $22.0M | $7.4M | −$14.6M | 66% |
| 44 | [Tucson Medical Center](https://troveproject.com/hospitals/tucson-medical-center/index.md) | Tucson | $1.0M | $10.4M | +$9.3M | 90% |
| 79 | [Verde Valley Medical Center](https://troveproject.com/hospitals/verde-valley-medical-center/index.md) | Cottonwood | $10.2M | $3.5M | −$6.7M | 66% |

## Other matched nonprofit hospital systems in Arizona (20)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Dignity Health](https://troveproject.com/hospitals/#h=941196203) | Phoenix | 94-1196203 | 22 | $136.9M | not reported | 2023-06-30 |
| [Banner Health](https://troveproject.com/hospitals/#h=450233470) | Phoenix | 45-0233470 | 28 | $122.2M | $107.8M | 2022-12-31 |
| [Dignity Community Care](https://troveproject.com/hospitals/#h=815009488) | Chandler | 81-5009488 | 11 | $58.8M | $69.4M | 2023-06-30 |
| [Honorhealth](https://troveproject.com/hospitals/#h=860181654) | Phoenix | 86-0181654 | 6 | $154.9M | $35.6M | 2022-12-31 |
| [Phoenix Childrens Hospital](https://troveproject.com/hospitals/#h=860422559) | Phoenix | 86-0422559 | 1 | $2.1M | not reported | 2022-12-31 |
| [Yuma Regional Medical Center](https://troveproject.com/hospitals/#h=866007596) | Yuma | 86-6007596 | 1 | $4.4M | $4.1M | 2023-09-30 |
| [Yavapai Regional Medical Center](https://troveproject.com/hospitals/#h=860098923) | Prescott | 86-0098923 | 1 | $5.3M | $4.6M | 2023-06-30 |
| [Kingman Regional Medical Center](https://troveproject.com/hospitals/#h=942916102) | Kingman | 94-2916102 | 1 | $780K | $2.3M | 2023-06-30 |
| [Summit Healthcare](https://troveproject.com/hospitals/#h=860320447) | Show Low | 86-0320447 | 1 | $249K | $121K | 2022-12-31 |
| [Tuba City Reg Health Care Corp](https://troveproject.com/hospitals/#h=43651340) | Tuba City | 04-3651340 | 1 | not reported | not reported | 2023-09-30 |
| [Cobre Valley Reg. Medical Center](https://troveproject.com/hospitals/#h=860732836) | Globe | 86-0732836 | 1 | $4.3M | $131K | 2022-12-31 |
| [Mt. Graham Regional Medical Center](https://troveproject.com/hospitals/#h=237094247) | Safford | 23-7094247 | 1 | $334K | $398K | 2022-12-31 |
| [Copper Queen Comm. Hosp.](https://troveproject.com/hospitals/#h=860334996) | Bisbee | 86-0334996 | 1 | $235K | $925K | 2023-06-30 |
| [Sage Memorial Hospital](https://troveproject.com/hospitals/#h=237314364) | Ganado | 23-7314364 | 1 | $0 | not reported | 2023-09-30 |
| [Wickenburg Community Hospital](https://troveproject.com/hospitals/#h=860096775) | Wickenburg | 86-0096775 | 1 | $62K | $65K | 2022-12-31 |
| [Winslow Memorial Hospital](https://troveproject.com/hospitals/#h=860107344) | Winslow | 86-0107344 | 1 | $374K | $352K | 2023-09-30 |
| [La Paz Regional Hospital](https://troveproject.com/hospitals/#h=860260959) | Parker | 86-0260959 | 1 | $179K | $463K | 2023-09-30 |
| [Benson Hospital](https://troveproject.com/hospitals/#h=866007695) | Benson | 86-6007695 | 1 | $292K | $293K | 2022-12-31 |
| [White Mountain Regional Hospital](https://troveproject.com/hospitals/#h=860171900) | Springerville | 86-0171900 | 1 | $23K | $77K | 2022-12-31 |
| [Northern Cochise Community Hospital](https://troveproject.com/hospitals/#h=860208451) | Willcox | 86-0208451 | 1 | $55K | $74K | 2022-12-31 |

## Query Arizona hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'AZ' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/arizona/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
