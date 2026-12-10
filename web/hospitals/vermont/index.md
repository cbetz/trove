# Vermont nonprofit hospital charity care (TY2022)

trove matches 14 nonprofit hospital systems in Vermont across IRS Form 990 Schedule H (tax year 2022) and CMS Medicare cost reports (Worksheet S-10, FY2022–FY2023). 14 have both figures reported, and 3 meet the single-facility, same-period criteria for the ranked index.

Among the 3 ranked single-facility hospitals in Vermont, 1 list direct offsetting revenue in IRS line 7a column (d) and 3 report an amount on CMS Worksheet S-10 line 5. The two lines are defined differently, so they can differ even when both filings are completed correctly. A missing figure is published as not reported, never $0.

## Ranked single-facility hospitals in Vermont (3)

| National # | Hospital | City | IRS 7a (net) | CMS S-10 L23 | CMS − IRS | % of larger |
|---:|---|---|---:|---:|---:|---:|
| 159 | [University Of Vermont Medical Center](https://troveproject.com/hospitals/university-of-vermont-medical-center/index.md) | Burlington | $12.0M | $9.0M | −$3.0M | 25% |
| 399 | [Central Vermont Hospital](https://troveproject.com/hospitals/central-vermont-hospital/index.md) | Barre | $1.5M | $1.9M | +$388K | 21% |
| 459 | [Rutland Regional Medical Center](https://troveproject.com/hospitals/rutland-regional-medical-center/index.md) | Rutland | $2.8M | $2.6M | −$138K | 5% |

## Other matched nonprofit hospital systems in Vermont (11)

| Hospital or system | City | EIN | CCNs | IRS 7a (net) | CMS S-10 L23 | 990 period end |
|---|---|---|---:|---:|---:|---|
| [Southwestern Vermont Medical Center](https://troveproject.com/hospitals/#h=222563241) | Bennington | 22-2563241 | 1 | $862K | $1.3M | 2023-09-30 |
| [Northwestern Medical Center](https://troveproject.com/hospitals/#h=30266986) | Saint Albans | 03-0266986 | 1 | $693K | $714K | 2023-09-30 |
| [Northeastern Vt Regional Hospital](https://troveproject.com/hospitals/#h=36013761) | St Johnsbury | 03-6013761 | 1 | $783K | $845K | 2023-09-30 |
| [Brattleboro Memorial Hospital](https://troveproject.com/hospitals/#h=30107300) | Brattleboro | 03-0107300 | 1 | $313K | $352K | 2023-09-30 |
| [Porter Hospital](https://troveproject.com/hospitals/#h=30181058) | Middlebury | 03-0181058 | 1 | $770K | $1.4M | 2023-09-30 |
| [North Country Hospital & Health Ctr](https://troveproject.com/hospitals/#h=30185556) | Newport | 03-0185556 | 1 | $462K | $976K | 2023-09-30 |
| [Copley Hospital Inc.](https://troveproject.com/hospitals/#h=30179423) | Morrisville | 03-0179423 | 1 | $628K | $206K | 2023-09-30 |
| [Gifford Medical Center](https://troveproject.com/hospitals/#h=30179418) | Randolph | 03-0179418 | 1 | $1.6M | $367K | 2023-09-30 |
| [Mt Ascutney Hospital And Health Cent](https://troveproject.com/hospitals/#h=30183721) | Windsor | 03-0183721 | 1 | $154K | $137K | 2023-09-30 |
| [Springfield Hospital](https://troveproject.com/hospitals/#h=30179437) | Springfield | 03-0179437 | 1 | $309K | $237K | 2023-09-30 |
| [Grace Cottage Hospital](https://troveproject.com/hospitals/#h=30177161) | Townshend | 03-0177161 | 1 | $215K | $131K | 2023-09-30 |

## Query Vermont hospitals with DuckDB

```sql
SELECT hospital_name, ein,
       sched_h_financial_assistance_at_cost::BIGINT AS irs_7a_net,
       hcris_charity_care_cost::BIGINT AS cms_s10_line23,
       charity_gap::BIGINT AS cms_minus_irs
FROM 'https://troveproject.com/data/community_benefit_gap_2022.parquet'
WHERE state = 'VT' AND period_aligned
ORDER BY abs(charity_gap) DESC NULLS LAST;
```

Page: https://troveproject.com/hospitals/vermont/ (updated 2026-12-10). Full U.S. lookup: https://troveproject.com/hospitals/. Not medical, legal, or financial advice.
